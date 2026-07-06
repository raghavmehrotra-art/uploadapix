from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import structlog
from .crew import crew
from .guardrails import apply_guardrails

logger = structlog.get_logger(__name__)

app = FastAPI()

class TransactionRequest(BaseModel):
    transaction_id: str
    user_id: str
    amount: float
    currency: str
    location: str
    timestamp: str

class TransactionResponse(BaseModel):
    fraud_detected: bool
    risk_score: float
    action_plan: str

class OffsetRequest(BaseModel):
    transaction_id: str
    expected_location: str
    actual_location: str

class OffsetResponse(BaseModel):
    offset_detected: bool
    offset_value: float
    recommendation: str

@app.post("/analyze-transaction", response_model=TransactionResponse)
async def analyze_transaction(request: TransactionRequest):
    logger.info("Received transaction analysis request", transaction_id=request.transaction_id)
    apply_guardrails(request.dict())
    try:
        result = crew.kickoff("analyze_transaction", request.dict())
        return TransactionResponse(**result)
    except Exception as e:
        logger.error("Error analyzing transaction", error=str(e))
        raise HTTPException(status_code=400, detail="Invalid transaction data provided.")

@app.post("/detect-offsets", response_model=OffsetResponse)
async def detect_offsets(request: OffsetRequest):
    logger.info("Received location offset detection request", transaction_id=request.transaction_id)
    apply_guardrails(request.dict())
    try:
        result = crew.kickoff("detect_offsets", request.dict())
        return OffsetResponse(**result)
    except Exception as e:
        logger.error("Error detecting offsets", error=str(e))
        raise HTTPException(status_code=400, detail="Invalid location data provided.")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
