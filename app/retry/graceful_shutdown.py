import signal
import sys
import logging

class GracefulShutdown:
    def __init__(self, app_components):
        self.components = app_components
        self.logger = logging.getLogger("shutdown")
        signal.signal(signal.SIGINT, self.shutdown)
        signal.signal(signal.SIGTERM, self.shutdown)

    def shutdown(self, signum, frame):
        self.logger.info("Shutdown initiated.")
        for component in self.components:
            if hasattr(component, 'stop'):
                component.stop()
        sys.exit(0)
