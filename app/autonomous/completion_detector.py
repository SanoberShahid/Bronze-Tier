class CompletionDetector:
    @staticmethod
    def is_completed(task):
        return task.get("status") == "DONE"
