from domain.entities.machine import MachineTelemetry
from domain.interfaces.protocol import TelemetryPublisher
from infrastructure.cache.redis_client import RedisCache


class TelemetryProcessor:

    def __init__(
        self,
        publisher: TelemetryPublisher,
        cache: RedisCache
    ):
        self.publisher = publisher
        self.cache = cache

    async def process(self, telemetry: MachineTelemetry):
        await self.cache.set_latest(
            f"machine:{telemetry.machine_id}",
            telemetry.temperature
        )

        await self.publisher.publish(
            f"machines/{telemetry.machine_id}/telemetry",
            telemetry.__dict__
        )
