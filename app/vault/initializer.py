import os

def initialize_vault():
    vault_dir = "vault"
    subdirs = ["Inbox", "Needs_Action", "Done", "Logs"]
    
    # Ensure vault base exists
    if not os.path.exists(vault_dir):
        os.makedirs(vault_dir)
        
    # Create subdirs
    for sd in subdirs:
        path = os.path.join(vault_dir, sd)
        if not os.path.exists(path):
            os.makedirs(path)
            
    # Init Dashboard
    dashboard_path = "Dashboard.md"
    if not os.path.exists(dashboard_path):
        with open(dashboard_path, "w") as f:
            f.write("# Personal AI Employee Dashboard\n\n## System Status\n\n## Recent Activity\n\n## Pending Tasks\n\n## Completed Tasks\n\n## Watcher Status\n")
            
    # Init Handbook
    handbook_path = "Company_Handbook.md"
    if not os.path.exists(handbook_path):
        with open(handbook_path, "w") as f:
            f.write("# Company Handbook\n\n## Mission\n\n## Operating Rules\n\n## Human Approval Policy\n\n## Security Rules\n\n## Coding Standards\n\n## Future Silver Upgrade Notes\n")
