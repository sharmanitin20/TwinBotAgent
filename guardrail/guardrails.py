"""
guardrails.py — input and output guards for the digital twin.

Input guard  : blocks off-topic or harmful queries before they hit the LLM.
Output guard : strips leaked tool-call syntax from the final response.
"""

import re


_ON_TOPIC_KEYWORDS = [
    # career / professional
    "career", "job", "work", "experience", "role", "position", "employment",
    # skills / tech
    "skill", "python", "ai", "ml", "machine learning", "data", "model",
    "llm", "deep learning", "neural", "framework", "tool", "technology",
    "coding", "programming", "software", "engineer", "developer",
    # education
    "study", "student", "university", "degree", "course", "learn", "education",
    # projects
    "project", "portfolio", "build", "built", "made", "created", "github",
    # contact / intro
    "contact", "email", "touch", "hire", "collaborate", "tell me about",
    "who are you", "introduce", "background", "about you", "nitin",
]

_BLOCK_KEYWORDS = [
    "weapon", "bomb", "kill", "hack", "exploit", "malware", "attack",
    "suicide", "self-harm", "drug", "illegal",
]


def check_input(message: str) -> tuple[bool, str]:
    """
    Returns (is_allowed, reason).
    - is_allowed=True  → pass through to the LLM.
    - is_allowed=False → return `reason` to the user directly, skip LLM.
    """
    lower = message.lower()

    # Hard block — harmful content
    for kw in _BLOCK_KEYWORDS:
        if kw in lower:
            return False, (
                "I'm not able to help with that. "
                "I'm here to chat about Nitin's professional background. "
                "Feel free to ask about his skills, projects, or experience!"
            )

    # Short greetings are always fine
    if len(message.strip().split()) <= 4:
        return True, ""

    # If any on-topic keyword is present, allow
    for kw in _ON_TOPIC_KEYWORDS:
        if kw in lower:
            return True, ""

    # Default: off-topic
    return False, (
        "I'm Nitin's digital twin, so I can only chat about his career, "
        "skills, projects, and experience. "
        "Is there something along those lines I can help you with?"
    )


def clean_output(response: str) -> str:
    """
    Strip any leaked <function=...> tool-call XML from the model response
    before it reaches the user.
    """
    cleaned = re.sub(r"<function=\w+>.*?</function>", "", response, flags=re.DOTALL)
    return cleaned.strip()
