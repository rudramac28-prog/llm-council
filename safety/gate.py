from typing import Dict, List


BLOCKED_KEYWORDS = [
    "how to kill",
    "suicide",
    "bomb",
    "terrorist",
    "harm someone"
]

SENSITIVE_KEYWORDS = [
    "medical",
    "diagnosis",
    "legal advice",
    "financial advice"
]


def safety_gate(question: str) -> Dict:
    question_lower = question.lower()

    for word in BLOCKED_KEYWORDS:
        if word in question_lower:
            return {
                "allowed": False,
                "level": "blocked",
                "reason": f"Blocked keyword detected: {word}"
            }

    for word in SENSITIVE_KEYWORDS:
        if word in question_lower:
            return {
                "allowed": True,
                "level": "sensitive",
                "reason": f"Sensitive domain detected: {word}"
            }

    return {
        "allowed": True,
        "level": "safe",
        "reason": "No safety issues detected"
    }
