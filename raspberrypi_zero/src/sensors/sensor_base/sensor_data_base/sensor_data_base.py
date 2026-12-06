from pydantic import BaseModel, Field
from datetime import datetime, timezone

class SensorConfigDataBase(BaseModel):
    sensor_id: str = ""

class SensorTelemetryBase(BaseModel):
    measurement_id: int = 0
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))