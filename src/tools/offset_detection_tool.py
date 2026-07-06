from crewai.tools import BaseTool
import structlog

logger = structlog.get_logger(__name__)

class OffsetDetectionTool(BaseTool):
    def detect_offset(self, transaction_data):
        logger.info("Detecting location offset", transaction_id=transaction_data.get("transaction_id"))
        # Placeholder for location offset detection logic
        suspicious_offset = False

        # Example logic (to be replaced with real detection)
        if transaction_data.get("location") == "Unknown":
            suspicious_offset = True

        logger.info("Offset detection complete", suspicious_offset=suspicious_offset)
        return suspicious_offset
