import json
import os

class StateManager:
    def __init__(self, state_file="state.json"):
        self.state_file = state_file

    def save_state(self, state):
        with open(self.state_file, "w") as f:
            json.dump(state, f)

    def load_state(self):
        if os.path.exists(self.state_file):
            with open(self.state_file, "r") as f:
                return json.load(f)
        return {}
