import os
from app.watchers.gmail_watcher import GmailWatcher
from app.watchers.whatsapp_watcher import WhatsAppWatcher
from app.skills.create_plan import CreatePlanSkill
from app.orchestrator import Orchestrator

def test_silver_tier_workflow():
    # Test Watchers
    GmailWatcher().check_emails()
    WhatsAppWatcher().check_messages()
    assert os.path.exists("vault/Needs_Action/Important_Client_Request.md")
    
    # Test Plan
    CreatePlanSkill().execute({})
    assert os.path.exists("vault/Plans/Daily_Plan.md")
    
    # Test Approval
    os.rename("vault/Needs_Action/Important_Client_Request.md", "vault/Pending_Approval/Important_Client_Request.md")
    Orchestrator().approve_task("Important_Client_Request.md")
    assert os.path.exists("vault/Approved/Important_Client_Request.md")
    print("All tests passed.")
