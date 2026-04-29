import json
import os
from collections import Counter
from typing import Dict, Any


def summarize_diff_results(diff_results_file: str, verbose: bool = True) -> Dict[str, Any]:

    if not os.path.exists(diff_results_file):
        raise FileNotFoundError(f"Results file not found: {diff_results_file}")

    with open(diff_results_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    summary: Dict[str, Any] = {}

    for filename, snippets in data.items():
        if not snippets:
            continue

        classification_counter = Counter()
        parse_errors = 0
        model_counter = Counter()

        for snippet in snippets:
            parsed = snippet.get("parsed", {})
            if parsed.get("parse_error"):
                parse_errors += 1

            classification = parsed.get("classification") or snippet.get("raw", "").lower()
            if classification:
                classification_counter[classification.lower()] += 1

            model_name = snippet.get("model") or snippet.get("model_chosen")
            if model_name:
                model_counter[model_name] += 1

        summary[filename] = {
            "total_snippets": len(snippets),
            "classifications": dict(classification_counter),
            "parse_errors": parse_errors,
            "model_usage": dict(model_counter),
        }

    if verbose:
        for file, stats in summary.items():
            print(f"File: {file}")
            print(f"  Total snippets: {stats['total_snippets']}")
            print(f"  Classifications: {stats['classifications']}")
            print(f"  Parse errors: {stats['parse_errors']}")
            print(f"  Model usage: {stats['model_usage']}")
            print("-" * 60)

    return summary
