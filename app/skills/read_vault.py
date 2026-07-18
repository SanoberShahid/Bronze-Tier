from app.skills.base import BaseSkill
import os

class ReadVaultSkill(BaseSkill):
    def execute(self, task_data: dict):
        file_path = task_data.get("file_path")
        if file_path and os.path.exists(file_path):
            with open(file_path, "r") as f:
                return f.read()
        return None
