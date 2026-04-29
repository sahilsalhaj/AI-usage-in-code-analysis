import json
import logging
import os
import time
import argparse
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Dict, List, Optional
from config import CONCURRENCY, RETRIES, BACKOFF_BASE, TOKEN_LIMIT, CHUNK_OVERLAP_TOKENS, CHUNK_SIZE_TOKENS
from project_analysis_test import summarize_diff_results


load_dotenv()

from choose_model import select_model
from diff_parser import parse_diff_file
from mistral_client import analyze_code
from chunks import get_tokenizer, create_overlapping_chunks
LARGE_MODEL_NAME = "mistral-large-latest"
SMALL_MODEL_NAME = "mistral-small-latest"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)


def _extract_balanced_json(s: str) -> Optional[str]:
    start = s.find("{")
    if start == -1:
        return None
    depth = 0
    for i in range(start, len(s)):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[start : i + 1]
    return None


def robust_json_parse(text: str) -> Any:
    import re, json

    text = re.sub(r"```(?:json)?", "", text, flags=re.IGNORECASE)
    text = re.sub(r"```", "", text)
    text = text.strip()
    text = text.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")

    try:
        return json.loads(text)
    except Exception:
        pass

    candidate = _extract_balanced_json(text)
    if candidate:
        try:
            return json.loads(candidate)
        except Exception:
            cand = re.sub(r",(\s*[}\]])", r"\1", candidate)
            cand = cand.replace("\t", " ")
            cand = re.sub(r'\\"{2,}', '"', cand)
            try:
                return json.loads(cand)
            except Exception:
                pass

    for match in re.finditer(r"\{.*?\}", text, re.DOTALL):
        try:
            return json.loads(match.group())
        except Exception:
            continue

    try:
        if "'" in text and '"' not in text:
            return json.loads(text.replace("'", '"'))
    except Exception:
        pass

    return {"parse_error": True, "raw": text}




def _analyze_with_retries(model: str, code_chunk: str, max_retries: int, backoff_base: float) -> Dict[str, Any]:
    last_exc = None
    for attempt in range(1, max_retries + 1):
        try:
            raw = analyze_code(model, code_chunk)
            parsed = robust_json_parse(raw)
            return {"model": model, "raw": raw, "parsed": parsed, "success": True}
        except Exception as e:
            last_exc = e
            wait = backoff_base * (2 ** (attempt - 1))
            logger.warning(
                "API call failed (attempt %d/%d) — retrying in %.1fs: %s",
                attempt, max_retries, wait, str(e),
            )
            time.sleep(wait)
    return {"model": model, "success": False, "error": str(last_exc)}


def analyze_diff_dict(
    diff_dict: Dict[str, List[str]],
    concurrency: int,
    max_retries: int,
    backoff_base: float,
    force_large_model: bool = False,
    force_small_model: bool = False,
) -> Dict[str, List[Dict[str, Any]]]:

    results: Dict[str, List[Dict[str, Any]]] = {k: [None] * len(v) for k, v in diff_dict.items()}

    def _worker(fname: str, idx: int, code_chunk: str) -> Dict[str, Any]:
        if force_large_model:
            logger.info("Forcing large model for analysi.")
            model_choice = LARGE_MODEL_NAME
            nlines = len(code_chunk.splitlines())
            complexity = 'forced'
        elif force_small_model: 
            logger.info("Forcing small model for analysis.")
            model_choice = SMALL_MODEL_NAME
            nlines = len(code_chunk.splitlines())
            complexity = 'forced'
        else:
            model_choice, nlines, complexity = select_model(code_chunk)

        info = {
            "filename": fname,
            "index": idx,
            "lines": nlines,
            "complexity": complexity,
            "model_chosen": model_choice,
            "code": code_chunk,
        }

        if model_choice == "na" and (not force_large_model or force_small_model):
            info.update({
                "success": True,
                "raw": None,
                "parsed": {
                    "classification": "human",
                    "confidence": 100,
                    "AI probability": "low",
                    "evidence": ["Code too short"]
                }
            })
        else:
            analysis = _analyze_with_retries(
                model_choice,
                code_chunk,
                max_retries=max_retries,
                backoff_base=backoff_base
            )
            info.update(analysis)

        return info

    if concurrency > 1:
        logger.info("Running analysis with concurrency=%d", concurrency)
        futures = []
        with ThreadPoolExecutor(max_workers=concurrency) as ex:
            for fname, blocks in diff_dict.items():
                for idx, block in enumerate(blocks):
                    futures.append(ex.submit(_worker, fname, idx, block))
            for fut in as_completed(futures):
                res = fut.result()
                results[res["filename"]][res["index"]] = res
    else:
        for fname, blocks in diff_dict.items():
            for idx, block in enumerate(blocks):
                res = _worker(fname, idx, block)
                results[fname][idx] = res

    return results


def save_results_json(results: Dict[str, Any], out_path: str) -> None:
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, ensure_ascii=False)
    logger.info("Saved JSON results to %s", out_path)


def _summarize(results: Dict[str, List[Dict[str, Any]]]) -> None:
    total_files = len(results)
    total_blocks = sum(len(v) for v in results.values())
    success = sum(1 for blocks in results.values() for b in blocks if b and b.get("success"))
    failed = total_blocks - success
    logger.info(
        "Processed %d files, %d code-blocks: %d success, %d failed",
        total_files, total_blocks, success, failed,
    )

def generate_diff_labels(diff_results_file, base_name: str, label_flag: str):
    import os
    import json
    from collections import Counter

    with open(diff_results_file, "r", encoding="utf-8") as f:
        diff_with_analysis = json.load(f)

    final_labels = {}

    for fname, chunks in diff_with_analysis.items():
        llm_called = any(
            chunk.get("model_chosen") not in ("na", None) for chunk in chunks
        )

        if not chunks:
            final_labels[fname] = {
                "Classification": "Human",
                "AI Probability": "No_AI",
                "LLM Called": False
            }
            continue

        class_counts = Counter()
        prob_counts = Counter()
        for chunk in chunks:
            parsed = chunk.get("parsed", {})
            classification = parsed.get("classification", "AI Assisted")
            ai_prob = parsed.get("AI probability", "medium").lower()
            class_counts[classification.lower()] += 1
            prob_counts[ai_prob] += 1

        max_class_count = max(class_counts.values())
        top_classes = [k for k, v in class_counts.items() if v == max_class_count]
        if len(top_classes) > 1:
            final_class = "AI Assisted"
        else:
            if top_classes[0] == "ai assisted":
                final_class = "AI Assisted"
            elif top_classes[0] == "ai":
                final_class = "AI"
            else:
                final_class = top_classes[0].title()

        if final_class.lower() == "human" or not llm_called:
            final_prob = "No_AI"
        else:
            max_prob_count = max(prob_counts.values())
            top_probs = [k for k, v in prob_counts.items() if v == max_prob_count]
            final_prob = "Medium" if len(top_probs) > 1 else top_probs[0].title()
            final_prob = f"AI_{final_prob}"

        final_labels[fname] = {
            "Classification": final_class,
            "AI Probability": final_prob,
            "LLM Called": llm_called
        }

    os.makedirs("code_labels", exist_ok=True)

    json_file = os.path.join("code_labels", f"{base_name}_diff_labels.json")
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(final_labels, f, indent=2, ensure_ascii=False)
    print(f"Labels saved to {json_file}")

    prob_map = {"low": 1, "medium": 2, "high": 3}
    rev_map = {1: "Low", 2: "Medium", 3: "High"}
    values = [
        prob_map[v["AI Probability"].lower().replace("ai_", "")]
        for v in final_labels.values()
        if v["LLM Called"] and v["AI Probability"] != "No_AI"
    ]

    if values:
        most_common_val = Counter(values).most_common(1)[0][0]
        most_common_prob = rev_map[most_common_val]
    else:
        most_common_prob = "Low"

    if label_flag.lower() != "no":
        txt_file = os.path.join("code_labels", f"{base_name}_ai_label.txt")
        with open(txt_file, "w", encoding="utf-8") as f:
            f.write(f"AI_{most_common_prob}\n")
        print(f"Majority probability saved to {txt_file}")



def main():
    parser = argparse.ArgumentParser(description="Analyze a .diff file for AI-generated code.")
    parser.add_argument(
         "--model",
        choices=["small", "large"],
        default=None,
        help="Select which mistral model to use (small or large)."
    )
    parser.add_argument(
        "--diff",
        type=str,
        required=True,
        help="Path to the .diff file."
    )
    parser.add_argument(
        "--label",
        choices=["yes", "no"],
        default="yes",
        help="Whether to generate .txt label summary (yes/no)."
    )

    args = parser.parse_args()

    diff_file = args.diff
    if not os.path.exists(diff_file):
        logger.error("Specified diff file %s not found!", diff_file)
        return

    os.makedirs("diff_logs", exist_ok=True)
    base_name = os.path.splitext(os.path.basename(diff_file))[0]
    out_json = os.path.join("diff_logs", f"diff_results_{base_name}.json")

    logger.info("Parsing diff file: %s", diff_file)
    diff_dict = parse_diff_file(diff_file)
    if not diff_dict:
        logger.error("No qualifying additions found in the diff file. Exiting.")
        return

    tokenizer = get_tokenizer(
        "mistral-large-latest" if args.model == "large" else "mistral-small-latest"
    )

    chunked_diff_dict = {}
    for filename, code_blocks in diff_dict.items():
        chunked_blocks = []
        for snippet in code_blocks:
            token_count = len(tokenizer.encode(snippet).ids)
            if token_count > TOKEN_LIMIT:
                logger.warning(
                    "Snippet in %s exceeds token limit (%d). Chunking...",
                    filename, token_count
                )
                chunked_snippets = create_overlapping_chunks(
                    snippet,
                    tokenizer,
                    chunk_size=CHUNK_SIZE_TOKENS,
                    overlap_size=CHUNK_OVERLAP_TOKENS
                )
                chunked_blocks.extend(chunked_snippets)
            else:
                chunked_blocks.append(snippet)
        chunked_diff_dict[filename] = chunked_blocks

    diff_dict = chunked_diff_dict
    logger.info("Finished processing snippets. Proceeding to analysis.")

    results = analyze_diff_dict(
        diff_dict,
        concurrency=CONCURRENCY,
        max_retries=RETRIES,
        backoff_base=BACKOFF_BASE,
        force_large_model=(args.model == "large"),
        force_small_model=(args.model == "small"),
    )
    save_results_json(results, out_json)
    summarize_diff_results(out_json, verbose=True)
    _summarize(results)
    generate_diff_labels(out_json, base_name, args.label)



if __name__ == "__main__":
    main()