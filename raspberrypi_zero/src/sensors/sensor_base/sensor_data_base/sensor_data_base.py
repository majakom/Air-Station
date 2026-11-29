from pydantic import BaseModel
from datetime import datetime, timezone

class SensorConfigDataBase(BaseModel):
    sensor_id: str = ""

class SensorTelemetryBase(BaseModel):
    measurement_id: int = 0
    timestamp: datetime = datetime.now(timezone.utc)