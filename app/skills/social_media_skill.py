from app.skills.base import BaseSkill

class SocialMediaSkill(BaseSkill):
    def __init__(self, platform):
        self.platform = platform

    def execute(self, task_data: dict):
        print(f"Publishing to {self.platform}: {task_data.get('content')}")
        return True
