class ErrorClassifier:
    @staticmethod
    def classify(exception: Exception) -> str:
        if isinstance(exception, ConnectionError):
            return "TRANSIENT"
        elif isinstance(exception, ValueError):
            return "FATAL"
        return "UNKNOWN"
