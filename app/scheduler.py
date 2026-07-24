import time
from app.watchers.gmail_watcher import start_gmail_watcher
from app.watchers.whatsapp_watcher import start_whatsapp_watcher
from threading import Thread

def run_scheduler():
    print("Scheduler: Starting watchers...")
    t1 = Thread(target=start_gmail_watcher)
    t2 = Thread(target=start_whatsapp_watcher)
    t1.start()
    t2.start()
    
    # Keep the scheduler running
    while True:
        time.sleep(60)

if __name__ == "__main__":
    run_scheduler()
