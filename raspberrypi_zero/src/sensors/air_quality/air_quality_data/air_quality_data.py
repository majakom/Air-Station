from sensors.sensor_base.sensor_data_base.sensor_data_base import *

from dataclasses import dataclass
from pydantic import BaseModel, field_validator
import board

class AirQualityHardwareData(BaseModel):
    pin: object = board.D4

    @field_validator("pin", mode="before")
    @classmethod
    def resolve_pin(cls, value):
        if isinstance(value, str) and value.startswith("board."):
            pin_name = value.split(".", 1)[1]
            return getattr(board, pin_name)
        return value

@dataclass
class AirQualityRecord(SensorTelemetryBase):
    #TODO: research this sensor TMP:
    co2: int = 0
