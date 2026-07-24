import time
import logging

def retry_handler(func, *args, **kwargs):
    retries = 3
    for i in range(retries):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Attempt {i+1} failed: {e}")
            time.sleep(1)
    raise Exception("Max retries exceeded")
