from sensors.sensor_base.sensor_data_base.sensor_data_base import *

from pydantic import BaseModel, Field
import json

class SDS011HardwareData(BaseModel):
    port: str = "/dev/",
    baudrate: int = 0,
    timeout: int = 0,

class SDS011Record(SensorTelemetryBase):
    pm25: float = 0.0
    pm10: float = 0.0

    def get_full_message(self) -> str:
        message = {
            "sourceMessageId": self.measurement_id,
            "pm25MicrogramsPerCubicMeter": self.pm25,
            "pm10MicrogramsPerCubicMeter": self.pm10,
            "measuredAtUtc": self.timestamp.isoformat(),
        }
        return json.dumps(message)
