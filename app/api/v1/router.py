from fastapi import APIRouter, Depends, HTTPException
import datetime
import time

from app.api.v1.models import uviReadingPayload, luxReadingPayload
from app.controller import MemoryDatabaseController

router = APIRouter()
_uvi_db_controller_instance = MemoryDatabaseController()
_lux_db_controller_instance = MemoryDatabaseController()

def get_uvi_db_controller():
    return _uvi_db_controller_instance

def get_lux_db_controller():
    return _lux_db_controller_instance

@router.get("/is-alive", status_code=200)
async def is_alive():
    """
    Health check endpoint to verify the service is running.
    """
    return {"status": "OK"}

@router.post("/uvi-reading", status_code=200)
async def uvi_reading(
    reading: uviReadingPayload,
    db_controller: MemoryDatabaseController = Depends(get_uvi_db_controller)
):
    """
    Endpoint to receive UVI readings.
    Expects a JSON payload with UVI, component ID,and timestamp data.
    """
    # Extract data from the reading
    component_id = reading.componentId
    uvi = reading.uvi
    timestamp = reading.timestamp
    
    # Replace null or missing timestamp with current time in milliseconds
    if timestamp == "null" or timestamp is None:
        # Get current time in milliseconds since epoch
        current_time_ms = int(time.time() * 1000)
        timestamp = current_time_ms
        # Update the timestamp in the reading data
        reading.timestamp = str(current_time_ms)
    
    # Print the fields to console
    print(f"Component ID: {component_id}")
    print(f"UVI: {uvi}")
    print(f"Timestamp: {timestamp}")
    
    # Process and store the reading (placeholder for future implementation)
    db_controller.store_uvi_reading(reading)
    return {"message": "UVI reading received", "data": reading}

@router.get("/uvi-readings", status_code=200)
async def get_uvi_readings(
    db_controller: MemoryDatabaseController = Depends(get_uvi_db_controller)
):
    """
    Endpoint to retrieve all UVI readings grouped by component ID.
    """
    return db_controller.get_grouped_readings()

@router.get("/uvi-readings/{component_id}", status_code=200)
async def get_uvi_readings_by_component(
    component_id: str,
    db_controller: MemoryDatabaseController = Depends(get_uvi_db_controller)
):
    """
    Endpoint to retrieve all UVI readings for a specific component ID.
    """
    return db_controller.get_readings_by_component(component_id)

@router.get("/uvi-readings/{component_id}/latest", status_code=200)
async def get_latest_uvi_reading_by_component(
    component_id: str,
    db_controller: MemoryDatabaseController = Depends(get_uvi_db_controller)
):
    """
    Endpoint to retrieve the latest UVI reading for a specific component ID.
    """
    latest_reading = db_controller.get_latest_reading_by_component(component_id)
    if not latest_reading:
        raise HTTPException(status_code=404, detail="No readings found for the specified component ID")
    return latest_reading

@router.post("/lux-reading", status_code=200)
async def lux_reading(
    reading: luxReadingPayload,
    db_controller: MemoryDatabaseController = Depends(get_lux_db_controller)
):
    """
    Endpoint to receive LUX readings.
    Expects a JSON payload with LUX, component ID, and timestamp data.
    """
    # Extract data from the reading
    component_id = reading.componentId
    lux = reading.lux
    timestamp = reading.timestamp
    
    # Replace null or missing timestamp with current time in milliseconds
    if timestamp == "null" or timestamp is None:
        # Get current time in milliseconds since epoch
        current_time_ms = int(time.time() * 1000)
        timestamp = current_time_ms
        # Update the timestamp in the reading data
        reading.timestamp = str(current_time_ms)
    
    # Print the fields to console
    print(f"Component ID: {component_id}")
    print(f"LUX: {lux}")
    print(f"Timestamp: {timestamp}")
    
    # Process and store the reading
    db_controller.store_lux_reading(reading)
    return {"message": "LUX reading received", "data": reading}

@router.get("/lux-readings", status_code=200)
async def get_lux_readings(
    db_controller: MemoryDatabaseController = Depends(get_lux_db_controller)
):
    """
    Endpoint to retrieve all LUX readings grouped by component ID.
    """
    return db_controller.get_grouped_readings()

@router.get("/lux-readings/{component_id}", status_code=200)
async def get_lux_readings_by_component(
    component_id: str,
    db_controller: MemoryDatabaseController = Depends(get_lux_db_controller)
):
    """
    Endpoint to retrieve all LUX readings for a specific component ID.
    """
    return db_controller.get_readings_by_component(component_id)

@router.get("/lux-readings/{component_id}/latest", status_code=200)
async def get_latest_lux_reading_by_component(
    component_id: str,
    db_controller: MemoryDatabaseController = Depends(get_lux_db_controller)
):
    """
    Endpoint to retrieve the latest LUX reading for a specific component ID.
    """
    latest_reading = db_controller.get_latest_reading_by_component(component_id)
    if not latest_reading:
        raise HTTPException(status_code=404, detail="No readings found for the specified component ID")
    return latest_reading
