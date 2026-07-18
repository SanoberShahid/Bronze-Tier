import logging
import os
from datetime import datetime

def setup_logging(log_dir: str):
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    logging.basicConfig(
        filename=os.path.join(log_dir, 'app.log'),
        level=logging.INFO,
        format='%(asctime)s - %(message)s'
    )

def log_event(filename: str, action: str, destination: str):
    timestamp = datetime.now().isoformat()
    logging.info(f"{timestamp} | {filename} | {action} | {destination}")
