import redis.asyncio as redis
from src.api.core.config import settings

redis_client: redis.Redis | None = None


async def get_redis() -> redis.Redis:
    return redis_client
