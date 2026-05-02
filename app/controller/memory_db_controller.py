from typing import List, Dict, Optional, Union
from app.api.v1.models import uviReadingPayload, luxReadingPayload
from app.data import MemoryDatabase

class MemoryDatabaseController:
    def __init__(self):
        self.memory_db = MemoryDatabase()

    def store_uvi_reading(self, reading: uviReadingPayload) -> None:
        """Passes the UVI reading payload to the memory database for storage."""
        self.memory_db.save_reading(reading)

    def store_lux_reading(self, reading: luxReadingPayload) -> None:
        """Passes the LUX reading payload to the memory database for storage."""
        self.memory_db.save_reading(reading)

    def get_all_readings(self) -> List[Union[uviReadingPayload, luxReadingPayload]]:
        """Retrieves all readings from the memory database."""
        return self.memory_db.get_all_readings()

    def get_readings_by_component(self, component_id: str) -> List[Union[uviReadingPayload, luxReadingPayload]]:
        """Retrieves readings for a specific component ID from the memory database."""
        return self.memory_db.get_readings_by_component(component_id)

    def get_grouped_readings(self) -> Dict[str, List[Union[uviReadingPayload, luxReadingPayload]]]:
        """Retrieves all readings grouped by component ID."""
        readings = self.get_all_readings()
        grouped_readings = {}
        for reading in readings:
            if reading.componentId not in grouped_readings:
                grouped_readings[reading.componentId] = []
            grouped_readings[reading.componentId].append(reading)
        return grouped_readings

    def get_latest_reading_by_component(self, component_id: str) -> Optional[Union[uviReadingPayload, luxReadingPayload]]:
        """Retrieves the latest reading for a specific component ID."""
        readings = self.get_readings_by_component(component_id)
        if not readings:
            return None
        return max(readings, key=lambda r: int(r.timestamp) if r.timestamp else 0)