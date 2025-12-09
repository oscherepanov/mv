from abc import ABC, abstractmethod
from typing import List, Optional

from mvvm.domain.entities.task import Task


class TaskRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Task]: pass

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]: pass

    @abstractmethod
    def insert(self, task: Task) -> Task: pass

    @abstractmethod
    def delete(self, task_id: int) -> bool: pass

    @abstractmethod
    def update(self, task: Task) -> bool: pass