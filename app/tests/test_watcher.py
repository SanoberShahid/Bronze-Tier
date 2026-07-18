import pytest
from watchdog.observers import Observer
from app.watchers.file_watcher import VaultHandler

def test_watcher_initialization():
    observer = Observer()
    handler = VaultHandler()
    assert isinstance(handler, VaultHandler)
    # Check if we can schedule (basic init validation)
    try:
        observer.schedule(handler, ".", recursive=False)
        observer.stop()
    except Exception:
        pytest.fail("Watcher could not schedule handler")
