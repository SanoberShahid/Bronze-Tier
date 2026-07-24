from app.skills.base import BaseSkill
from app.vault.logger import log_event
import os

class EmailSkill(BaseSkill):
    def execute(self, task_data: dict):
        # Check if task is in Approved
        task_name = task_data.get("task_name")
        approved_path = os.path.join("vault", "Approved", task_name)
        
        if os.path.exists(approved_path):
            print(f"EmailSkill: Sending approved email for {task_name}...")
            # Placeholder for Email MCP interaction
            log_event(task_name, "EMAIL_SENT", "Email_MCP")
        else:
            print(f"EmailSkill: Task {task_name} not found in Approved folder.")
