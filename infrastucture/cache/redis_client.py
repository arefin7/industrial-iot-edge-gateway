import redis.asyncio as redis
from config.settings import settings


class RedisCache:
    def __init__(self):
        self._client = redis.from_url(settings.redis_url)

    async def set_latest(self, key: str, value: str, ttl: int = 30):
        await self._client.set(key, value, ex=ttl)

    async def get_latest(self, key: str):
        return await self._client.get(key)
