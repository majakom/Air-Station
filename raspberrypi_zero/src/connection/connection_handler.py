from connection.config_handler import ConfigHandler
from connection.mqtt_client import MQTTClient

import logging
from pathlib import Path

class ConnectionHandler:
    def __init__(self, config_pathname: Path, all_sensors: dict):
        super().__init__()
        self._config_pathname = config_pathname
        self._sensors = all_sensors
        self._setup()

    def _setup(self):
        self._setup_logging()
        self._loader()

    def _setup_logging(self):
        logging.basicConfig(level=logging.DEBUG)
        self._logger = logging.getLogger(__name__)

    def _loader(self):
        """
        Load connection configuration from YAML file.
        """
        self._config = ConfigHandler(config_pathname=self._config_pathname)

    def start(self):
        """
        Start MQTT client connection
        """
        print("0")
        self.client_mqtt = MQTTClient(config=self._config)
        self.client_mqtt.start()
        print("1")
        print(self.client_mqtt)

    def stop(self):
        """
        Disconnect MQTT client
        """
        # self.client_mqtt.disconnect()
        pass