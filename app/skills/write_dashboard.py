from app.skills.base import BaseSkill
from datetime import datetime

class WriteDashboardSkill(BaseSkill):
    def execute(self, task_data: dict):
        activity = task_data.get("activity")
        dashboard_path = "Dashboard.md"
        with open(dashboard_path, "a") as f:
            f.write(f"- {datetime.now()}: {activity}\n")
        return True
