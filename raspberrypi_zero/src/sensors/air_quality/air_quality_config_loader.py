from sensors.air_quality.air_quality_data.air_quality_data import *
from sensors.sensor_base.sensor_config_loader_base import SensorConfigLoaderBase

from pathlib import Path
import yaml

class AirQualityConfigLoader(SensorConfigLoaderBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname)
        self._setup()

    def _setup(self):
        self._setup_logging()
        self._config_setter()

    def _config_setter(self):
        """
        Load config for path "res/sensors/*.yaml"
        """
        try:
            self.pin = AirQualityHardwareData(pin=self.config_hardware["pin"]).pin
        except Exception as e:
            self.logger.error(f"Failed loading config file for air quality: {self.config_pathname} - {e}")