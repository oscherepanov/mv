from typing import List, Optional

from mvp.application.interfaces.task_service import TaskService
from mvp.domain.entities.task import Task
from mvp.domain.repositories.task_repository import TaskRepository


class TaskServiceImp(TaskService):
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def get_all_tasks(self) -> List[Task]:
        return self.repository.get_all()

    def get_task(self, task_id: int) -> Optional[Task]:
        return self.repository.get_task_by_id(task_id)

    def add_task(self, title: str, description: str = "") -> Task:
        if not title or not title.strip():
            raise ValueError("Заголовок задачи не может быть пустым")

        task = Task(title=title, description=description, id=0)
        return self.repository.insert(task)

    def update_task(self, task_id: int, title: str = None,
                    description: str = None) -> bool:
        if title is not None:
            if not title.strip():
                raise ValueError("Заголовок задачи не может быть пустым")

        return self.repository.update(task_id, Task(id=0, title=title, description=description))

    def delete_task(self, task_id: int) -> bool:
        return self.repository.delete(task_id)
