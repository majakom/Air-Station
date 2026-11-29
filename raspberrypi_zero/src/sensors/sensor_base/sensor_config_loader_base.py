from sensors.sensor_base.sensor_data_base.sensor_data_base import *
from sensors.sensor_base.sensor_data_base.topic_data_base import *

import threading
from abc import ABC, abstractmethod
import logging
import yaml
from pathlib import Path

class SensorConfigLoaderBase(ABC, threading.Thread):
    def __init__(self, config_pathname: Path):
        super().__init__()
        self._setup_logging()
        self.config_pathname = self._make_root() / config_pathname
        self.device_config_pathname = self._make_device_config_path()
        self._loader_sensor_config()
        self._topic_setter()
        self._setup_counter_file()
        
    def _setup_logging(self):
        logging.basicConfig(level=logging.DEBUG)
        self.logger = logging.getLogger(__name__)

    @abstractmethod
    def _config_setter(self):
        raise NotImplementedError

    def _loader_sensor_config(self):
        """
        Load config for path "res/sensors/*.yaml"
        """
        try:
            with self.config_pathname.open("r", encoding="utf-8") as f:
                config = yaml.safe_load(f)
                config = config["sensor"]
                self.config_hardware = config["hardware"]
                self.config_topic = config["topic"]
        except FileNotFoundError:
            self.logger.error(f"Config file {self.config_pathname} not found")
        except Exception as e:
            self.logger.error(f"An exception occured during loading of config file: {self.config_pathname}: {e}")

    def _topic_setter(self):
        """
        Set topic per sensor
        """
        try:
            self.topic = TelemetryTopicDataBase(_sensor_id=self.config_topic["sensor_id"], _category=self.config_topic["category"]).send_topic
        except Exception as e:
            self.logger.error(f"Failed creating topics for sensor: {e}")

    def _setup_counter_file(self):
        """
        Sets name for each sensor that inherits from this class so they can create local counter files.
        """
        try:
            counter_file = Path(self.config_pathname.parent)  / Path("messages") / Path(f"{self.config_topic["sensor_id"]}")
            if not counter_file.exists():
                counter_file.parent.mkdir(parents=True, exist_ok=True)
            self.counter_file = counter_file
        except Exception as e:
            self.logger.error(f"Failed to create/find sensor counter file {self.counter_file}: {e}")

    @staticmethod
    def _make_root() -> Path:
        """
        Find path for sensor config
        """
        root = Path(__file__).resolve().parent
        return root / Path("res") / Path("sensors")

    @staticmethod
    def _make_device_config_path() -> Path:
        """
        Find path for device config
        """
        return SensorConfigLoaderBase._make_root() / Path("res") / Path("device") / Path("config.yaml")

        