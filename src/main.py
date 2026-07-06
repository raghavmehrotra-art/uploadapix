from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .agent import FraudInvestigatorAgent
from .guardrails import toxicity_check, relevance_check
import structlog

logger = structlog.get_logger(__name__)

app = FastAPI()

class TransactionRequest(BaseModel):
    transaction_id: str
    amount: float
    currency: str
    location: str
    chargeback_history: list[str] = []

class TransactionResponse(BaseModel):
    fraud_detected: bool
    recommendations: list[str]
    confidence_score: float

@app.post("/analyze_transaction", response_model=TransactionResponse)
async def analyze_transaction(request: TransactionRequest):
    logger.info("Received transaction analysis request", transaction_id=request.transaction_id)
    try:
        # Guardrail checks
        toxicity_check(request)
        relevance_check(request)

        # Analyze transaction
        agent = FraudInvestigatorAgent()
        result = agent.analyze(request.dict())

        return TransactionResponse(**result)
    except ValueError as e:
        logger.error("Error analyzing transaction", error=str(e))
        raise HTTPException(status_code=400, detail="Invalid request format or missing required fields.")
    except Exception as e:
        logger.error("Unexpected error", error=str(e))
        raise HTTPException(status_code=500, detail="Internal server error.")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
