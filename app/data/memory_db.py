from typing import List, Union

from app.api.v1.models import uviReadingPayload, luxReadingPayload


class MemoryDatabase:
    def __init__(self):
        # A strongly-typed list holding Pydantic models in memory
        self.readings: List[Union[uviReadingPayload, luxReadingPayload]] = []

    def save_reading(self, reading: Union[uviReadingPayload, luxReadingPayload]) -> None:
        """
        Receives a reading payload and stores it.
        """
        self.readings.append(reading)

    def get_all_readings(self) -> List[Union[uviReadingPayload, luxReadingPayload]]:
        """Returns all stored readings."""
        return self.readings

    def get_readings_by_component(self, component_id: str) -> List[Union[uviReadingPayload, luxReadingPayload]]:
        """Returns readings for a specific component ID."""
        return [reading for reading in self.readings if reading.componentId == component_id]