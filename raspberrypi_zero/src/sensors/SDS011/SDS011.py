from sensors.SDS011.SDS011_data.SDS011_data import *
from sensors.SDS011.SDS011_config_loader import SDS011ConfigLoader
from sensors.sensor_base.sensor_base import SensorBase

from pathlib import Path
from typing import Optional
import time
import serial

class SDS011(SensorBase):
    def __init__(self, config_pathname: Path):
        super().__init__(config_pathname=config_pathname, ConfigClass=SDS011ConfigLoader)

    def _setup_device(self):
        """
        Setup UART for sensor
        """
        try:
            self.port_serial = serial.Serial(
                port=self.config.port,
                baudrate=self.config.baudrate,
                timeout=self.config.timeout,
            )
        except Exception as e:
            self.logger.error(f"Error while setting up serial BUS for SDS011: {e}")

    def _verified_checksum(self, data: list) -> bool:
        """
        Checksum verification. Returns True if checksum match.
        """
        try:
            if sum(data[2:8]) & 0xFF != data[8]:
                return False
            return True
        except Exception as e:
            self.logger.error(f"Error while calculating checksum for SDS011: {e}")
            return False

    def _check_length(self, data: list) -> bool:
        """
        Check length of data. Returns True if length is valid.
        """
        try:
            if len(data) != 10:
                return False
            return True
        except Exception as e:
            self.logger.error(f"Error while checking length of data from SDS011: {e}")
            return False

    def _check_data_format(self, data: list) -> bool:
        """
        Check data format. Returns True if data format is valid.
        """
        try:
            if data[0] != 0xAA or data[1] != 0xC0:
                return False
            if data[9] != 0xAB:
                return False
            return True
        except Exception as e:
            self.logger.error(f"Error while checking data format from SDS011: {e}")
            return False

    def _read_sensor_data(self) -> Optional[list]:
        """
        Read sensor data from SDS011
        """
        try:
            data = self.port_serial.read(10)
            if not self._check_length(data=data):
                return None
            if not self._check_data_format(data=data):
                return None
            if not self._verified_checksum(data=data):
                return None
            return data
        except Exception as e:
            self.logger.error(f"Error while reading sensor data from SDS011: {e}")
            return None

    def _handle_any_pm(self, data: list) -> Optional[float]:
        """
        Get from input any pm data based on input list
        """
        try:
            return int.from_bytes(data, "little") / 10
        except Exception as e:
            self.logger.error(f"Error while getting from input PM25: {e}")
            return None

    def publish(self):
        """
        Publish via MQTT sensor data from SDS011
        """
        try:
            data = self._read_sensor_data()
            pm25 = self._handle_any_pm(data=data[2:4])
            pm10 = self._handle_any_pm(data=data[4:6])
            if data and pm10 and pm25:
                newSDS011Record = SDS011Record(
                    measurement_id=self.next_id(),
                    pm25=pm25,
                    pm10=pm10
                )
                self.client_mqtt.publish(topic=self.config.topic, message=newSDS011Record.get_full_message())
            else:
                self.logger.error(f"Incorrect message from SDS011 - not sending...")
        except Exception as e:
            self.logger.error(f"Failed sending record message for SDS011: {e}")

    def run(self):
        while True:
            self.publish()
            time.sleep(10)
   
    def stop(self):
        """
        Close serial port connection for SDS011
        """
        try:
            self.port_serial.close()
        except Exception as e:
            self.logger.error(f"Error while stopping SDS011: {e}")