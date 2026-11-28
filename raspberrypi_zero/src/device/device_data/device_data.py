from dataclasses import dataclass
from pydantic import BaseModel

@dataclass
class DeviceIdData(BaseModel):
    device_id: str = ""