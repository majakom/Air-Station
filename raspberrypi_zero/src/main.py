from sensors_manager_service import SensorManagerService

from pathlib import Path

if __name__ == "__main__":
    CONNECTION_FILENAME = Path("config.yaml")

    new_service = SensorManagerService(connection_config_pathname=CONNECTION_FILENAME)
    new_service.start()

    new_service.join()