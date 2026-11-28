from sensors.DHT22.DHT22_config_loader import DHT22ConfigLoader
from sensors.DHT22.DHT22_data.DHT22_data import DHT22Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import adafruit_dht
import board
from pathlib import Path
from datetime import datetime, timezone

class DHT22(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname)
        self._setup()

    def _setup(self):
        self._loader()
        self._setup_device()

    def _loader(self):
        """
        Load config file for DHT22 sensor from given pathname
        """
        try:
            self.config = DHT22ConfigLoader(config_pathname=self.config_pathname)
        except Exception as e:
            self.logger.error(f"Could not open the config file for DHT22: %s", e , exc_info=True)

    def _setup_device(self):
        self.logger.info(self.config)
        print("PIN:")
        print(self.config.pin)
        self.device = adafruit_dht.DHT22(board.D17, use_pulseio=False)
        print(self.device)
        while True:
            try:
                temperature = self.device.temperature
                humidity = self.device.humidity

                print(f"Temperature: {temperature} °C")
                print(f"Humidity: {humidity}%")

            except RuntimeError as e:
                print(f"Sensor read error: {e}")

            time.sleep(2)

    def read_temperature(self) -> float:
        return self.device.temperature

    def read_humidity(self) -> float:
        return self.device.humidity

    def publish(self):
        """
        Send record of data for DHT22
        """
        try:
            self.client_mqtt.publish(
                topic=self.config.topic,
                 message=DHT22Record(
                    id_measurement=0,
                    temperature=self.read_temperature(),
                    humidity=self.read_humidity()
                 )
            )
        except Exception as e:
            self.logger.error(f"Failed sending record message for DHT22: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)

    def stop(self):
        pass
