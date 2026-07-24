import os
from app.skills.base import BaseSkill
from app.vault.logger import log_event

class CreatePlanSkill(BaseSkill):
    def execute(self, task_data: dict):
        # Read from Needs_Action
        needs_action_dir = os.path.join("vault", "Needs_Action")
        files = os.listdir(needs_action_dir)
        
        if not files:
            print("No tasks found in Needs_Action.")
            return
            
        # Create a plan file
        plan_content = "# Daily Plan\n\n"
        for file in files:
            plan_content += f"- [ ] {file}\n"
            
        plan_path = os.path.join("vault", "Plans", "Daily_Plan.md")
        with open(plan_path, "w") as f:
            f.write(plan_content)
            
        log_event("Daily_Plan.md", "CREATED", "Plans")
        print(f"PlanningSkill: Plan created at {plan_path}")
