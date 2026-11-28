from device.device_data.device_data import *

import logging
from typing import Optional
from pathlib import Path

class DeviceConfigHandler:
    """
    Class for finding Device identifier
    """
    def __init__(self, config_device_pathname: Path):
        self._config_device_pathname: Path = config_device_pathname
        self._setup()

    def _setup(self):
        self._setup_logging()

    def _setup_logging(self):
        logging.basicConfig(level=logging.DEBUG)
        self._logger = logging.getLogger(__name__)

    def get_device_id(self) -> Optional[str]:
        """
        Get unique identifier of Raspberry Pi 2W device
        """
        try:
            with self._config_device_pathname.open("r", encoding="utf-8") as f:
                self.device_config = yaml.safe_load(f)
                self.device_config = self.config_device["device"]
                self.device_id = DeviceIdData(device_id=device_id).device_id
        except Exception as e:
            self._logger.error(f"Failed to find device identifier: {e}")
            return None


