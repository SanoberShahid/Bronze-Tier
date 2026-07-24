import os
from typing import Dict, List

class TaskCompletionAnalyst:
    def __init__(self, vault_path: str = "vault"):
        self.vault_path = vault_path

    def get_task_metrics(self) -> Dict[str, int]:
        approved_dir = os.path.join(self.vault_path, "Approved")
        rejected_dir = os.path.join(self.vault_path, "Rejected")
        
        approved_tasks = len([f for f in os.listdir(approved_dir) if os.path.isfile(os.path.join(approved_dir, f))])
        rejected_tasks = len([f for f in os.listdir(rejected_dir) if os.path.isfile(os.path.join(rejected_dir, f))])
        
        return {
            "approved": approved_tasks,
            "rejected": rejected_tasks,
            "total": approved_tasks + rejected_tasks
        }
