from app.watchers.file_watcher import start_watcher
from app.vault.logger import setup_logging
from app.vault.initializer import initialize_vault
import os

def main():
    initialize_vault()
    vault_path = "./vault"
    log_dir = "vault/Logs"
    setup_logging(log_dir)
    print("Personal AI Employee started.")
    start_watcher(vault_path)

if __name__ == "__main__":
    main()
