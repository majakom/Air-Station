from dataclasses import dataclass

@dataclass
class TelemetryTopicDataBase:
    _device_id: str = "8c521f27-4d86-4c67-b5ac-eeb4555f5601"
    _sensor_id: str = ""
    _category: str = ""

    @property
    def send_topic(self) -> str:
        return f"smarthome/devices/{self._device_id}/sensors/{self._sensor_id}/telemetry/{self._category}"
