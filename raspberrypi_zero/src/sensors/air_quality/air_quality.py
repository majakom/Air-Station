from sensors.air_quality.air_quality_data.air_quality_data import *
from sensors.air_quality.air_quality_config_loader import AirQualityConfigLoader
from sensors.sensor_base.sensor_base import SensorBase

from pathlib import Path

class AirQuality(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=AirQualityConfigLoader)

    def _setup_device(self):
        pass

    def publish(self):
        pass

    def run(self):
        pass
   
    def stop(self):
        pass