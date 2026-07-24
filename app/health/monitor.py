import psutil
import logging
from datetime import datetime

class HealthMonitor:
    def __init__(self):
        self.logger = logging.getLogger("health_monitor")

    def get_health_report(self):
        report = {
            "timestamp": datetime.now().isoformat(),
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_usage": psutil.disk_usage('/').percent,
            "status": "HEALTHY" if psutil.cpu_percent() < 90 else "WARNING"
        }
        return report

    def log_health(self):
        report = self.get_health_report()
        self.logger.info(f"Health Status: {report}")
        return report
