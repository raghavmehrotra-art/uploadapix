import redis
import structlog

logger = structlog.get_logger(__name__)

class MemoryStore:
    def __init__(self, host='localhost', port=6379, db=0):
        self.client = redis.StrictRedis(host=host, port=port, db=db, decode_responses=True)
        logger.info("MemoryStore initialized", host=host, port=port, db=db)

    def set(self, key, value):
        try:
            self.client.set(key, value)
            logger.info("Set key in MemoryStore", key=key)
        except Exception as e:
            logger.error("Failed to set key in MemoryStore", key=key, error=str(e))

    def get(self, key):
        try:
            value = self.client.get(key)
            logger.info("Retrieved key from MemoryStore", key=key)
            return value
        except Exception as e:
            logger.error("Failed to retrieve key from MemoryStore", key=key, error=str(e))
            return None

    def delete(self, key):
        try:
            self.client.delete(key)
            logger.info("Deleted key from MemoryStore", key=key)
        except Exception as e:
            logger.error("Failed to delete key from MemoryStore", key=key, error=str(e))
