from abc import ABC, abstractmethod

class BaseMCPServer(ABC):
    @abstractmethod
    def handle_request(self, request):
        pass

    def health_check(self):
        return True
