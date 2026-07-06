import re
from fastapi import HTTPException
import structlog

logger = structlog.get_logger(__name__)

PII_PATTERNS = [
    r"\b\d{3}-\d{2}-\d{4}\b",  # SSN
    r"\b\d{4}-\d{4}-\d{4}-\d{4}\b",  # Credit Card
    r"\b\d{3}-\d{3}-\d{4}\b",  # Phone Number
    r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"  # Email
]

TOXICITY_PATTERNS = [
    r"\b(?:hate|violence|abuse)\b"
]

PROMPT_INJECTION_PATTERNS = [
    r"\b(?:shutdown|delete|drop)\b"
]

RELEVANT_KEYWORDS = ["transaction", "fraud", "location", "chargeback"]


def apply_guardrails(data: dict):
    for key, value in data.items():
        if isinstance(value, str):
            pii_detection(value)
            toxicity_check(value)
            prompt_injection_check(value)
            relevance_check(value)


def pii_detection(text: str):
    for pattern in PII_PATTERNS:
        if re.search(pattern, text):
            logger.warning("PII detected and redacted", text=text)
            raise HTTPException(status_code=400, detail="PII detected in input.")


def toxicity_check(text: str):
    for pattern in TOXICITY_PATTERNS:
        if re.search(pattern, text):
            logger.warning("Toxic content detected", text=text)
            text = re.sub(pattern, "[filtered]", text)


def prompt_injection_check(text: str):
    for pattern in PROMPT_INJECTION_PATTERNS:
        if re.search(pattern, text):
            logger.error("Prompt injection attempt detected", text=text)
            raise HTTPException(status_code=400, detail="Prompt injection detected.")


def relevance_check(text: str):
    if not any(keyword in text for keyword in RELEVANT_KEYWORDS):
        logger.error("Irrelevant data detected", text=text)
        raise HTTPException(status_code=422, detail="Irrelevant data provided.")
