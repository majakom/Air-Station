from sensors.SDS011.SDS011_data.SDS011_data import *
from sensors.SDS011.SDS011_config_loader import SDS011ConfigLoader
from sensors.sensor_base.sensor_base import SensorBase

from pathlib import Path

class SDS011(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=SDS011ConfigLoader)

    def _setup_device(self):
        pass

    def publish(self):
        pass

    def run(self):
        pass
   
    def stop(self):
        pass