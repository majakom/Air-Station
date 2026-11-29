from connection.mqtt_client import MQTTClient

import threading
from abc import ABC, abstractmethod
import logging
from pathlib import Path
from typing import Callable

class SensorBase(ABC, threading.Thread):
    def __init__(self, config_pathname: Path, ConfigClass: Callable):
        super().__init__()
        self.config_pathname = config_pathname
        self.ConfigClass = ConfigClass
        self._setup()

    def _setup(self):
        self._setup_logging()
        self._loader_config_class()
        self._setup_counter_file()
        self._setup_device()

    def _setup_logging(self):
        logging.basicConfig(level=logging.DEBUG)
        self.logger = logging.getLogger(__name__)

    def _loader_config_class(self):
        """
        Load config file for DHT22 sensor from given pathname
        """
        try:
            self.config = self.ConfigClass(config_pathname=self.config_pathname)
            print(self.config.counter_file)
        except Exception as e:
            self.logger.error(f"Could not open the config file: %s", e, exc_info=True)

    def setup_mqtt_client(self, mqtt_client: MQTTClient):
        """
        Set mqtt client class
        """
        self.client_mqtt = mqtt_client

    def _setup_counter_file(self):
        """
        Set counter file path
        """
        self._counter_file = self.config.counter_file

    def next_id(self) -> int:
        """
        Returns next id for this sensor. Used for sending messages.
        """
        last_id = (
            int(self._counter_file.read_text().strip())
            if self._counter_file.exists()
            else 0
        )
        next_id = last_id + 1
        temp_file = self._counter_file.with_suffix(".tmp")
        temp_file.write_text(str(next_id))
        temp_file.replace(self._counter_file)
        return next_id

    @abstractmethod
    def _setup_device(self):
        raise NotImplemented

    @abstractmethod
    def publish(self):
        raise NotImplemented

    @abstractmethod
    def run(self):
        raise NotImplemented

    @abstractmethod
    def stop(self):
        raise NotImplemented