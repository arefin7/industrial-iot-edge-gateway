from dataclasses import dataclass
from datetime import datetime


@dataclass
class MachineTelemetry:
    machine_id: str
    rpm: int
    temperature: float
    timestamp: datetime
