import time
import logging
from app.health.monitor import HealthMonitor

class Watchdog:
    def __init__(self, services):
        self.services = services
        self.monitor = HealthMonitor()
        self.logger = logging.getLogger("watchdog")

    def start(self):
        self.logger.info("Watchdog started.")
        while True:
            self.monitor.log_health()
            for service in self.services:
                if not service.is_running():
                    self.logger.warning(f"Service {service} is down. Restarting...")
                    service.start()
            time.sleep(60)
