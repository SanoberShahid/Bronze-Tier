import logging
import json
import os
from typing import List, Dict

class RalphLoop:
    def __init__(self, state_file: str = "ralph_state.json"):
        self.state_file = state_file
        self.logger = logging.getLogger("ralph_loop")
        self.state = self._load_state()

    def _load_state(self) -> Dict:
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return {"task_queue": [], "completed": []}

    def _save_state(self):
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f)

    def add_task(self, task: Dict):
        self.state["task_queue"].append(task)
        self._save_state()

    def run(self):
        self.logger.info("Starting autonomous loop.")
        while self.state["task_queue"]:
            task = self.state["task_queue"].pop(0)
            try:
                self.logger.info(f"Executing task: {task['id']}")
                # Execution Logic here
                self.state["completed"].append(task)
                self._save_state()
            except Exception as e:
                self.logger.error(f"Task failed: {e}")
                # Failure recovery logic
        self.logger.info("Loop finished.")
