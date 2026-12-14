from connection.connection_data.mqtt_data import MQTTData
from connection.connection_data.credentials_data import CredentialsData
from connection.connection_data.certificates_data import CertificatesData


from pathlib import Path
import logging
import yaml
from dotenv import load_dotenv
import os

class ConfigHandler:
    def __init__(self, config_pathname: Path):
        self.certificates_data = None
        self.config_pathname = config_pathname
        self._setup()

    def _setup(self):
        self._setup_logging()
        self._handle_config_path()
        self._load_config()
        self._load_env()

    def _setup_logging(self):
        logging.basicConfig(level=logging.DEBUG)
        self._logger = logging.getLogger(__name__)

    def _handle_config_path(self):
        """
        Find all necessary paths for configuration and certificates
        """
        self._config_pathname = self._make_root() / Path(self.config_pathname)
        self._check_if_path_exists(self._config_pathname)

    def _load_config(self):
        """
        Open config file from "res/connection/*.yaml"
        """
        try:
            with self._config_pathname.open("r", encoding="utf-8") as f:
                config = yaml.safe_load(f)
                config = config["mqtt_data"]
                self._handle_certificates_data(config=config["certificates"])
        except Exception as e:
            self._logger.error(f"Error during reading config file: {self.config_path} - {e}")

    def _handle_certificates_data(self, config: dict):
        """
        Manage certificates data
        """
        try:
            certificates_path = self._make_certificates_path()
            ca_crt = certificates_path / Path(config["ca_crt"])
            client_crt = certificates_path / Path(config["client_crt"])
            client_key = certificates_path / Path(config["client_key"])
            self.certificates_data = CertificatesData(ca_crt=ca_crt,
                                                      client_crt=client_crt,
                                                      client_key=client_key)
            self._check_if_path_exists(self.certificates_data.ca_crt)
            self._check_if_path_exists(self.certificates_data.client_crt)
            self._check_if_path_exists(self.certificates_data.client_key)
        except Exception as e:
            self._logger.error(f"Error during accessing certificates paths: {e} %s", e, exc_info=True)

    def _load_env(self):
        """
        Load .env data
        """
        try:
            env_path = self._make_env_path()
            self._check_if_path_exists(path=env_path)
            load_dotenv(dotenv_path=env_path)
            self._handle_mqtt_credentials_data()
            self._handle_mqtt_network_data()
        except Exception as e:
            self._logger.error(f"Error during reading .env file - {e}")

    def _handle_mqtt_credentials_data(self):
        """
        Handle credentials for MQTT connection
        """
        try:
            self.credentials_data = CredentialsData(username=os.getenv("USERNAME_STATION"),
                                                    password=os.getenv("PASSWORD_STATION"),)
            self.username = self.credentials_data.username
            self.password = self.credentials_data.password
        except Exception as e:
            self._logger.error(f"Error during reading .env file with credentials - {e}")

    def _handle_mqtt_network_data(self):
        """
        Handle network data for MQTT connection
        """
        try:
            self.mqtt_data = MQTTData(host=os.getenv("MQTT_HOST"),
                                      port=os.getenv("MQTT_PORT"),)
            self.host = self.mqtt_data.host
            self.port = self.mqtt_data.port
        except Exception as e:
            self._logger.error(f"Error during reading .env file with mqtt - {e}")

    def _check_if_path_exists(self, path: Path):
        """
        Check if path exists
        """
        if os.path.exists(path):
            self._logger.debug(f"Path {path} exists")
        else:
            raise FileNotFoundError(f"Path {path} does not exist")

    @staticmethod
    def _make_certificates_path() -> Path:
        return ConfigHandler._make_root() / Path("certificates")

    @staticmethod
    def _make_env_path() -> Path:
        return ConfigHandler._make_root() / Path("env") / Path(".env")

    @staticmethod
    def _make_root() -> Path:
        root = Path(__file__).resolve().parent.parent.parent
        return root / Path("res") / Path("connection")
