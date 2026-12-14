from sensors.SDS011.SDS011_data.SDS011_data import *
from sensors.sensor_base.sensor_config_loader_base import SensorConfigLoaderBase

from pathlib import Path
import yaml

class SDS011ConfigLoader(SensorConfigLoaderBase):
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
            config = SDS011HardwareData(port=self.config_hardware["port"],
                                        baudrate=self.config_hardware["baudrate"],
                                        timeout=self.config_hardware["timeout"])
            self.port = config.port
            self.baudrate = config.baudrate
            self.timeout = config.timeout
        except Exception as e:
            self.logger.error(f"Failed loading config file for SDS011: {self.config_pathname} - {e}")