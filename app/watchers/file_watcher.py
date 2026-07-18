import time
import shutil
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from app.vault.logger import log_event

class VaultHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            filename = os.path.basename(event.src_path)
            
            # Exclusions
            exclusions = ["Dashboard.md", "Company_Handbook.md", "Logs", "Needs_Action", "Done", "Inbox"]
            if filename in exclusions or "Needs_Action" in event.src_path or "Done" in event.src_path:
                return

            # Move to Needs_Action
            dest_dir = os.path.join("vault", "Needs_Action")
            if not os.path.exists(dest_dir):
                os.makedirs(dest_dir)
            
            dest_path = os.path.join(dest_dir, filename)
            shutil.move(event.src_path, dest_path)
            
            log_event(filename, "MOVED", dest_path)
            print(f"Vault change detected: {filename} moved to {dest_path}")

def start_watcher(path: str):
    event_handler = VaultHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
