from sensors.DHT22.DHT22_config_loader import DHT22ConfigLoader
from sensors.DHT22.DHT22_data.DHT22_data import DHT22Record
from sensors.sensor_base.sensor_base import SensorBase

import time
import adafruit_dht
from typing import Optional, Callable
import board
from pathlib import Path

class DHT22(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=DHT22ConfigLoader)

    def _setup_device(self):
        """
        Setup the DHT22 sensor
        """
        try:
            self.device = adafruit_dht.DHT22(self.config.pin, use_pulseio=False)
        except Exception as e:
            self.logger.error(f"Could not connect to DHT22 sensor: %s", e , exc_info=True)

    def _read_temperature(self) -> Optional[float]:
        """
        Read the temperature from the sensor
        """
        try:
            return self.device.temperature
        except Exception as e:
            self.logger.error(f"Could not read temperature from DHT22 sensor: {e}" , exc_info=True)

    def _read_humidity(self) -> Optional[float]:
        """
       Read the humidity from the sensor
       """
        try:
            return self.device.humidity
        except Exception as e:
            self._logger.error(f"Could not read DHT22 sensor humidity: {e}")

    def publish(self):
        """
        Send record of data for DHT22
        """
        try:
            newDHT22Record = DHT22Record(
                 measurement_id=self.next_id(),
                 temperature=self._read_temperature(),
                 humidity=self._read_humidity()
            )
            self.client_mqtt.publish(topic=self.config.topic, message=newDHT22Record.get_full_message())
        except Exception as e:
            self.logger.error(f"Failed sending record message for DHT22: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)

    def stop(self):
        pass
