import re
from fastapi import HTTPException
import structlog

logger = structlog.get_logger(__name__)

TOXICITY_PATTERNS = [
    re.compile(r"\b(?:hate|violence|abuse)\b", re.IGNORECASE),
]

RELEVANT_KEYWORDS = ["transaction", "fraud", "location", "chargeback"]


def toxicity_check(request):
    for pattern in TOXICITY_PATTERNS:
        if pattern.search(str(request)):
            logger.warning("Toxic content detected", content=str(request))
            raise HTTPException(status_code=400, detail="Toxic content detected.")


def relevance_check(request):
    content = str(request)
    if not any(keyword in content for keyword in RELEVANT_KEYWORDS):
        logger.warning("Irrelevant content detected", content=content)
        raise HTTPException(status_code=422, detail="Irrelevant content detected.")
