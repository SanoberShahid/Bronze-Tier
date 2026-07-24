from app.skills.base import BaseSkill
from app.vault.logger import log_event
import os

class LinkedInSkill(BaseSkill):
    def execute(self, task_data: dict):
        print("LinkedInSkill: Generating draft...")
        draft_content = "# LinkedIn Post Draft\n\n[Draft Content]"
        draft_path = os.path.join("vault", "Drafts", "LinkedIn_Draft.md")
        
        with open(draft_path, "w") as f:
            f.write(draft_content)
            
        log_event("LinkedIn_Draft.md", "CREATED", "Drafts")
        print(f"LinkedInSkill: Draft saved at {draft_path}")
