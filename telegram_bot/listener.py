"""
listener.py — polls Telegram for your replies and stores Q&A pairs.

Run alongside app.py:
    python telegram_bot/listener.py

Two ways to reply:
  1. Plain text  → used as the answer to the last unknown question automatically
  2. Q:/A: format → explicit, useful if you want to teach a different question

Each pair is saved to Data_me/qa_pairs.json immediately.
"""

import os
import json
import time
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

TOKEN       = os.getenv("TELEGRAM_TOKEN")
CHAT_ID     = str(os.getenv("TELEGRAM_CHAT_ID", ""))
QA_PATH     = os.path.join(os.path.dirname(__file__), "..", "Data_me", "qa_pairs.json")
OFFSET_PATH = os.path.join(os.path.dirname(__file__), ".telegram_offset")
LAST_Q_PATH = os.path.join(os.path.dirname(__file__), ".last_question")

BASE_URL = f"https://api.telegram.org/bot{TOKEN}"


def _load_offset() -> int:
    try:
        return int(open(OFFSET_PATH).read().strip())
    except Exception:
        return 0

def _save_offset(offset: int):
    with open(OFFSET_PATH, "w") as f:
        f.write(str(offset))

def _load_last_question() -> str:
    try:
        return open(LAST_Q_PATH).read().strip()
    except Exception:
        return ""

def _save_last_question(q: str):
    with open(LAST_Q_PATH, "w") as f:
        f.write(q)

def _load_qa() -> list[dict]:
    try:
        with open(QA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def _save_qa(pairs: list[dict]):
    os.makedirs(os.path.dirname(QA_PATH), exist_ok=True)
    with open(QA_PATH, "w", encoding="utf-8") as f:
        json.dump(pairs, f, indent=2, ensure_ascii=False)

def _get_updates(offset: int) -> list[dict]:
    try:
        resp = requests.get(
            f"{BASE_URL}/getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=35,
        )
        return resp.json().get("result", [])
    except Exception as e:
        print(f"[listener] getUpdates failed: {e}")
        return []

def _confirm(question: str, answer: str):
    requests.post(
        f"{BASE_URL}/sendMessage",
        json={
            "chat_id": CHAT_ID,
            "text": f"✅ Saved!\n*Q:* {question}\n*A:* {answer}",
            "parse_mode": "Markdown",
        },
        timeout=10,
    )

def _store(question: str, answer: str):
    pairs = _load_qa()
    pairs.append({"question": question, "answer": answer})
    _save_qa(pairs)
    print(f"[listener] Saved — Q: {question[:60]}")
    _confirm(question, answer)


def run():
    print(f"[listener] Started. chat_id={CHAT_ID}")
    offset = _load_offset()

    while True:
        updates = _get_updates(offset)

        for update in updates:
            offset = update["update_id"] + 1
            _save_offset(offset)

            msg = update.get("message", {})
            if str(msg.get("chat", {}).get("id")) != CHAT_ID:
                continue

            text = msg.get("text", "").strip()
            if not text:
                continue

            # Try explicit Q:/A: format first
            lines = text.splitlines()
            q, a = "", ""
            for line in lines:
                if line.lower().startswith("q:"):
                    q = line[2:].strip()
                elif line.lower().startswith("a:"):
                    a = line[2:].strip()

            if q and a:
                _store(q, a)
                _save_last_question("")  # clear pending question
            else:
                # Plain reply — use last unknown question as Q
                last_q = _load_last_question()
                if last_q:
                    _store(last_q, text)
                    _save_last_question("")  # clear once answered
                else:
                    print(f"[listener] No pending question to attach reply to: {text[:60]}")

        time.sleep(3)


if __name__ == "__main__":
    run()
