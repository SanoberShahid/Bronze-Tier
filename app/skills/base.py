from abc import ABC, abstractmethod

class BaseSkill(ABC):
    @abstractmethod
    def execute(self, task_data: dict):
        pass
