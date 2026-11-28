from connection.mqtt_client import MQTTClient

import threading
from abc import ABC, abstractmethod
import logging
from pathlib import Path

class SensorBase(ABC, threading.Thread):
    def __init__(self, config_pathname: Path):
        super().__init__()
        self.config_pathname = config_pathname
        self._setup_logging()

    def _setup_logging(self):
        logging.basicConfig(level=logging.DEBUG)
        self.logger = logging.getLogger(__name__)

    def setup_mqtt_client(self, mqtt_client: MQTTClient):
        """
        Set mqtt client class
        """
        self.client_mqtt = mqtt_client

    @abstractmethod
    def _setup(self):
        raise NotImplemented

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