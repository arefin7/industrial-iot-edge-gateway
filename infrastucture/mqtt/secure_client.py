import json
from domain.interfaces.protocol import TelemetryPublisher
from config.settings import settings
import asyncio_mqtt as aiomqtt


class MQTTPublisher(TelemetryPublisher):

    async def publish(self, topic: str, payload: dict) -> None:
        async with aiomqtt.Client(
            hostname=settings.mqtt_broker,
            port=settings.mqtt_port,
            client_id=settings.mqtt_client_id
        ) as client:
            await client.publish(topic, json.dumps(payload))
