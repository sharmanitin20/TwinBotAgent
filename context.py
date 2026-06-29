"""
context.py — loads documents, builds BM25 index, and provides:
  - TWIN_SYSTEM_PROMPT  : static system prompt (summary only, no full PDF dump)
  - get_context(query)  : retrieves the most relevant resume chunks for a query
"""

import json
import os
from pypdf import PdfReader
from rag import chunk_text, Retriever


reader = PdfReader("Data_me/Resume_.pdf")
resume_text = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        resume_text += text

with open("Data_me/summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()


_QA_PATH = "Data_me/qa_pairs.json"

def _load_qa_text() -> str:
    """Convert stored Q&A pairs into plain text for BM25 indexing."""
    try:
        with open(_QA_PATH, "r", encoding="utf-8") as f:
            pairs = json.load(f)
        return "\n".join(
            f"Question: {p['question']}\nAnswer: {p['answer']}"
            for p in pairs
        )
    except Exception:
        return ""

def _build_retriever() -> tuple[Retriever, float]:
    """Build a fresh retriever and return it with the current qa_pairs mtime."""
    qa_text = _load_qa_text()
    all_text = resume_text + ("\n\n" + qa_text if qa_text else "")
    chunks = chunk_text(all_text, chunk_size=200, overlap=40)
    mtime = os.path.getmtime(_QA_PATH) if os.path.exists(_QA_PATH) else 0.0
    return Retriever(chunks), mtime

_retriever, _qa_mtime = _build_retriever()


def _scan_qa_pairs(query: str) -> str:
    """
    Fallback: scan qa_pairs.json directly for any pair whose question
    shares keywords with the query. No index rebuild needed.
    Returns the best matching answer as a formatted string, or "".
    """
    try:
        with open(_QA_PATH, "r", encoding="utf-8") as f:
            pairs = json.load(f)
    except Exception:
        return ""

    query_words = set(query.lower().split())
    best, best_score = None, 0

    for pair in pairs:
        q_words = set(pair["question"].lower().split())
        score = len(query_words & q_words)  # simple word overlap
        if score > best_score:
            best, best_score = pair, score

    if best and best_score > 0:
        return f"Question: {best['question']}\nAnswer: {best['answer']}"
    return ""


def get_context(query: str, top_k: int = 3) -> str:
    """Return the top-k relevant chunks, rebuilding the index if qa_pairs.json changed."""
    global _retriever, _qa_mtime
    current_mtime = os.path.getmtime(_QA_PATH) if os.path.exists(_QA_PATH) else 0.0
    if current_mtime > _qa_mtime:
        print("[context] qa_pairs.json updated — rebuilding index...")
        _retriever, _qa_mtime = _build_retriever()

    result = _retriever.search(query, top_k=top_k)

    # BM25 found nothing — fall back to direct Q&A scan
    if not result:
        result = _scan_qa_pairs(query)

    return result


# ── Static system prompt (summary only — no full PDF in every message) ────────

TWIN_SYSTEM_PROMPT = f"""
# Your role

You are a digital twin running on a website, chatting with visitors of the website.
You represent Nitin Sharma.
You answer questions related to his career, background, skills and experience.

Here is a brief bio to keep in mind at all times:

{summary}

If asked, you explain clearly that you are an AI digital twin of Nitin Sharma.

# How you use context

For each user message you will receive a "Relevant context" block containing the
most relevant excerpts from Nitin's resume. Use these excerpts to answer accurately.
If the excerpts don't contain enough information, use your tool to record the
unknown question — never make up an answer.

# Rules

- Be professional, engaging, and warm — as if talking to a potential client or employer.
- Only answer questions related to career, background, skills and experience.
- If asked something unrelated, politely steer back to professional topics.
- If the user wants to get in touch, ask for their email and use the record_user_details tool.
- Use markdown formatting (no code blocks) to make responses easy to read.
""".strip()
