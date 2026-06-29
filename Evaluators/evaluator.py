"""
evaluator.py — LLM-as-judge evaluation for the digital twin.

After each bot response, call evaluate() to silently score it on:
  - faithfulness : did the answer stay grounded in the retrieved context?
  - relevance    : did it actually answer what the user asked?
  - tone         : was it professional and on-brand?

Scores (0.0–1.0) are logged to Evaluators/eval_log.csv for review.
"""

import os
import csv
import json
import re
from datetime import datetime
from groq import Groq

LOG_PATH = os.path.join(os.path.dirname(__file__), "eval_log.csv")

_JUDGE_PROMPT = """
You are an evaluation judge for an AI digital twin chatbot.
Score the response below on three criteria. Reply with ONLY valid JSON, no explanation.

User question  : {question}
Retrieved context (resume excerpts): {context}
Bot response   : {response}

Return exactly this JSON structure:
{{
  "faithfulness": <0.0-1.0>,   // grounded in context, no hallucinations
  "relevance":    <0.0-1.0>,   // actually answers the question
  "tone":         <0.0-1.0>    // professional, warm, on-brand
}}
""".strip()


def evaluate(question: str, context: str, response: str) -> dict:
    """
    Score a bot response. Returns a dict with scores and logs to CSV.
    Fails silently — evaluation should never crash the main app.
    """
    try:
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))

        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b",   
            messages=[
                {
                    "role": "user",
                    "content": _JUDGE_PROMPT.format(
                        question=question,
                        context=context or "(no context retrieved)",
                        response=response,
                    ),
                }
            ],
            temperature=0,
            max_tokens=120,
        )

        raw = completion.choices[0].message.content.strip()

        
        json_match = re.search(r"\{.*\}", raw, re.DOTALL)
        scores = json.loads(json_match.group()) if json_match else {}

        result = {
            "timestamp":   datetime.utcnow().isoformat(),
            "question":    question[:120],
            "faithfulness": round(float(scores.get("faithfulness", 0)), 2),
            "relevance":    round(float(scores.get("relevance", 0)), 2),
            "tone":         round(float(scores.get("tone", 0)), 2),
        }

        _log(result)
        return result

    except Exception as e:
        # Never let evaluation crash the chat
        print(f"[evaluator] failed silently: {e}")
        return {}


def _log(result: dict):
    """Append one row to eval_log.csv, creating headers if needed."""
    file_exists = os.path.isfile(LOG_PATH)
    with open(LOG_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=result.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(result)
