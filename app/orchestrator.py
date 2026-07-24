import os
import shutil
from app.vault.logger import log_event

class Orchestrator:
    def approve_task(self, task_name: str):
        src = os.path.join("vault", "Pending_Approval", task_name)
        dst = os.path.join("vault", "Approved", task_name)
        if os.path.exists(src):
            shutil.move(src, dst)
            log_event(task_name, "APPROVED", "Orchestrator")
            print(f"Orchestrator: Task {task_name} approved.")
            
    def reject_task(self, task_name: str):
        src = os.path.join("vault", "Pending_Approval", task_name)
        dst = os.path.join("vault", "Rejected", task_name)
        if os.path.exists(src):
            shutil.move(src, dst)
            log_event(task_name, "REJECTED", "Orchestrator")
            print(f"Orchestrator: Task {task_name} rejected.")
