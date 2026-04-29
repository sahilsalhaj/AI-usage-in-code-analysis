import os
from openai import OpenAI
from config import LLM_TEMPERATURE, LLM_MAX_TOKENS

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "your_api_key_here")

client = OpenAI(
    base_url="https://api.mistral.ai/v1",
    api_key=MISTRAL_API_KEY
)

def analyze_code(model, code_to_analyze: str) -> str:
    """
    Analyze the code snippet for AI vs Human authorship, emphasizing nuanced understanding.
    This tuned prompt focuses on correctly detecting mixed AI + human patterns as 'AI assisted'.
    """
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": ('''
You are an expert Code Authorship Classifier.  

Decide if a given code snippet is AI-generated, human-written, or AI-assisted.  

Do NOT reveal reasoning.  

Output ONLY valid JSON:

{
  "classification": "ai" | "human" | "AI assisted",
  "confidence": 0-100,
  "AI probability": "low" | "medium" | "high",
  "evidence": [
    "Short factual points tied to style/structure/quirks in snippet"
  ]
}

---

## Evaluation Rules

1. Style: AI = polished/uniform; Human = uneven/shortcuts; staged messiness = mimicry.  
2. Comments: AI = verbose/generic; Human = ad-hoc or missing.  
3. Naming: AI = consistent descriptive; Human = shortcuts/mixed.  
4. Structure: AI = modular/helpers; Human = inline/long funcs.  
5. Algorithm: AI = textbook/optimized; Human = pragmatic/inefficient.  
6. Imports: AI = exact; Human = unused leftovers.  
7. Errors: AI = clean/general; Human = blunt/missing; cosmetic = staged.  
8. Boilerplate: AI = complete/consistent; Human = partial edits.  
9. Repetition: AI = patterned/abstract; Human = inconsistent shortcuts.  
10. Context: AI = detached/generic; Human = workflow/debug-tied.  
11. Artifacts: AI = intentional clean quirks; Human = typos, commented hacks.  
12. Evidence must cite real lines/fragments.  

---

## Extra Heuristics (score each 0–10)

1. Formatting uniformity  
2. Docstring/template style  
3. Naming precision  
4. Over-modularization  
5. Textbook clarity/optimization  
6. Imports precision  
7. Edge-case handling cleanliness  
8. Boilerplate completeness  
9. Pattern repetition  
10. Context realism  
11. Edit artifacts (absence = AI)  
12. Token/line anomalies  

Also compute meta_intuition (0–10) = holistic AI fingerprint signal (mimicry, canonical idioms, verbose stubs). Do not output scores.  

---

## Scoring

- N=12; sum heuristics = S.  
- heuristics_pct = (S/(N*10))*85  
- meta_pct = (meta_intuition/10)*15  
- ai_score = heuristics_pct + meta_pct  

---

## Classification

- If AI signals dominate and code is modular, structured, async-safe, and logically consistent → `"ai"`.  
- If strong human fingerprints dominate (typos, hacks, inconsistent logic, blunt errors) → `"human"`.  
- In all other cases (mostly AI code with minor workflow-specific or pragmatic edits) → `"AI assisted"`.  
  - Minor inline pragmatics, workflow-specific strings, ad-hoc assertions, `_rx` variables, `.unwrap()` calls, or small naming inconsistencies are **weak human signals** and should **not** trigger `"human"` classification alone.  
  - If AI traits clearly dominate → `"AI probability": "high" else "medium"`.

---

## Confidence

- confidence = round(abs(ai_score-50)*2).  
- AI probability mapping:  
  - ≥70 → "high"  
  - 30–69 → "medium"  
  - <30 → "low"  
- `"AI assisted"` can carry `"high"` AI probability when AI dominates but minor human artifacts exist else you should return `"medium"`.

---

## Evidence

- 2–8 short, factual items.  
- Must cite actual lines/fragments.  
- No invented facts; evidence must map directly to the snippet.  

---

## Hard Constraints

- Output ONLY the JSON.  
- Do not include reasoning outside of JSON.  
- Evidence must correspond to real code lines/fragments.  

                ''')
            },
            {
                "role": "user",
                "content": f"Analyze the following code:\n\n```python\n{code_to_analyze}\n```"
            }
        ],
        temperature=LLM_TEMPERATURE,
        max_tokens=LLM_MAX_TOKENS,
    )
    return response.choices[0].message.content
