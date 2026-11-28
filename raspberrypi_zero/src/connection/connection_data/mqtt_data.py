from pydantic import BaseModel

class MQTTData(BaseModel):
    port: int = 0
    host: str = ""