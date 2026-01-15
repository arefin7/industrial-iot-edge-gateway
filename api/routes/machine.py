from fastapi import APIRouter
from datetime import datetime
from domain.entities.machine import MachineTelemetry
from application.telemetry.processor import TelemetryProcessor
from infrastructure.mqtt.secure_client import MQTTPublisher
from infrastructure.cache.redis_client import RedisCache

router = APIRouter()

processor = TelemetryProcessor(
    publisher=MQTTPublisher(),
    cache=RedisCache()
)


@router.get("/machines/{machine_id}")
async def get_machine_status(machine_id: str):
    return {
        "machine_id": machine_id,
        "status": "RUNNING"
    }


@router.put("/machines/{machine_id}/speed")
async def update_machine_speed(machine_id: str, rpm: int):
    telemetry = MachineTelemetry(
        machine_id=machine_id,
        rpm=rpm,
        temperature=0.0,
        timestamp=datetime.utcnow()
    )

    await processor.process(telemetry)

    return {"result": "Speed update command issued"}
