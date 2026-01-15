from abc import ABC, abstractmethod


class TelemetryPublisher(ABC):

    @abstractmethod
    async def publish(self, topic: str, payload: dict) -> None:
        pass
