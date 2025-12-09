from abc import ABC, abstractmethod
from typing import List, Optional

from mvp.domain.entities.task import Task


class TaskService(ABC):
    @abstractmethod
    def get_all_tasks(self) -> List[Task]:
        ...

    @abstractmethod
    def get_task(self, task_id: int) -> Optional[Task]:
        ...

    @abstractmethod
    def add_task(self, title: str, description: str = "") -> Task:
        ...
    @abstractmethod
    def update_task(self, task_id: int, title: str = None,
                    description: str = None) -> bool:
        ...

    @abstractmethod
    def delete_task(self, task_id: int) -> bool:
        ...
