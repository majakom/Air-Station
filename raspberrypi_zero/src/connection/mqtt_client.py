from connection.config_handler import ConfigHandler

import logging
import paho.mqtt.client as mqtt
import uuid
import ssl
import threading

class MQTTClient(threading.Thread):
    def __init__(self, config: ConfigHandler):
        super().__init__()
        self.config = config
        self._setup()

    def _setup(self):
        self._logging_setup()

    def _logging_setup(self):
        logging.basicConfig(level=logging.DEBUG)
        self._logger = logging.getLogger(__name__)

    def run(self):
        """
        Run MQTT client as a thread
        """
        try:
            self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, str(uuid.uuid4()))
            self.client.tls_set(
                ca_certs=self.config.certificates_data.ca_crt,
                certfile=self.config.certificates_data.client_crt,
                keyfile=self.config.certificates_data.client_key,
                cert_reqs=ssl.CERT_REQUIRED,
                tls_version=ssl.PROTOCOL_TLS_CLIENT,
            )
            self.client.tls_insecure_set(False)
            self.client.username_pw_set(self.config.username, self.config.password)
            self.client.on_connect = self._on_connect
            self.client.on_message = self._on_message
            self.client.on_disconnect = self._on_disconnect
            self.client.connect(self.config.host, self.config.port)
            self.client.loop_forever()
        except Exception as e:
            self._logger.error(f"Error occured during mqtt client run: {e} %s", e, exc_info=True)

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            self._logger.error("MQTT connection failed: %s", reason_code)
            return
        self._logger.info("Connected to MQTT broker")
    
    def _on_message(self, client, userdata, message):
        """
        Action on message
        """
        self._logger.info(f"Message received: {message.payload.decode()}")

    def _on_disconnect(self, client, userdata, disconnect_flags, reason_code, properties):
        """
        Action on disconnection
        """
        self._logger.info(f"Disconnecting... ")

    def publish(self, message: str, topic: str):
        """
        Publish message on topic
        """
        self._logger.info(f"Publishing {message} ---> {topic}")
        self.client.publish(topic, message)

    def disconnect(self):
        """
        Disconnect client
        """
        while True:
            try:
                self.client.reconnect()
                if not self.client.is_connected():
                    time.sleep(20)
            except Exception as e:
                self._logger.error(f"Error occured during mqtt client reconnection: {e}")
                time.sleep(20)


