"""
notifier.py — sends a message to your Telegram chat.

Used by tools.py when an unknown question is recorded.
The message includes the question and a reply instruction so you know
exactly what to type back to teach the bot.
"""

import os
import requests

LAST_Q_PATH = os.path.join(os.path.dirname(__file__), ".last_question")


def notify(question: str) -> bool:
    """
    Send the unknown question to your Telegram.
    Returns True on success, False on failure (never raises).
    """
    token   = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("[telegram] TELEGRAM_TOKEN or TELEGRAM_CHAT_ID not set — skipping")
        return False

    text = (
        f"❓ *Unknown question from your digital twin:*\n\n"
        f"`{question}`\n\n"
        f"Reply to this message with the answer and I'll remember it for next time."
    )

    try:
        resp = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text, "parse_mode": "Markdown"},
            timeout=10,
        )
        if resp.ok:
            # Save question so listener can pair a plain-text reply to it
            with open(LAST_Q_PATH, "w") as f:
                f.write(question)
        return resp.ok
    except Exception as e:
        print(f"[telegram] notify failed: {e}")
        return False
