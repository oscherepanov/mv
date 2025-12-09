import json
import os
from typing import List, Optional

from mvp.domain.entities.task import Task
from mvp.domain.repositories.task_repository import TaskRepository


class TaskRepositoryImp(TaskRepository):
    def __init__(self, storage_file: str = "tasks.json"):
        self.storage_file = storage_file
        self._ensure_storage_exists()

    def _ensure_storage_exists(self):
        if not os.path.exists(self.storage_file):
            self._save_data([])

    def _load_data(self) -> List[Task]:
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                return [Task.from_dict(item) for item in json.load(f)]
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_data(self, tasks: List[Task]):
        try:
            data = [task.to_dict() for task in tasks]
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False

    def get_all(self) -> List[Task]:
        return self._load_data()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        tasks = self._load_data()
        for task in tasks:
            if task.id == task_id:
                return task
        return None

    def insert(self, task: Task) -> Task:
        tasks = self._load_data()

        if not task.id:
            new_id = max([task.id for task in tasks], default=0) + 1
            task.id = new_id

        tasks.append(task)
        success = self._save_data(tasks)

        if success:
            return task
        else:
            raise Exception("Failed to save task to storage")

    def update(self, task_id: int, updates: Task) -> bool:
        tasks = self._load_data()

        for task in tasks:
            if task.id == task_id:
                task.title = updates.title
                task.description = updates.description
                success = self._save_data(tasks)
                return success

        return False

    def delete(self, task_id: int) -> bool:
        tasks = self._load_data()
        initial_count = len(tasks)

        tasks = [task for task in tasks if task.id != task_id]

        if len(tasks) < initial_count:
            success = self._save_data(tasks)
            return success

        return False