import redis
import structlog

logger = structlog.get_logger(__name__)

class RedisMemory:
    def __init__(self, host='localhost', port=6379, db=0):
        self.client = redis.StrictRedis(host=host, port=port, db=db)
        logger.info("Redis client initialized", host=host, port=port, db=db)

    def set(self, key, value):
        try:
            self.client.set(key, value)
            logger.info("Value set in Redis", key=key)
        except Exception as e:
            logger.error("Failed to set value in Redis", key=key, error=str(e))

    def get(self, key):
        try:
            value = self.client.get(key)
            logger.info("Value retrieved from Redis", key=key)
            return value
        except Exception as e:
            logger.error("Failed to get value from Redis", key=key, error=str(e))
            return None

    def delete(self, key):
        try:
            self.client.delete(key)
            logger.info("Key deleted from Redis", key=key)
        except Exception as e:
            logger.error("Failed to delete key from Redis", key=key, error=str(e))
