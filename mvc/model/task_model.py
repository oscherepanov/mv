import json
import os

from mvc.model.task import Task
from mvc.util.observer import Observer


class TaskModel:
    def __init__(self, storage="tasks.json"):
        self.storage = storage
        self.tasks = []

        self.observers = []
        self._load_tasks()

    def add_observer(self, observer: Observer):
        self.observers.append(observer)

    def remove_observer(self, observer: Observer):
        self.observers.remove(observer)

    def _notify_observers(self):
        for observer in self.observers:
            observer.update()

    def _load_tasks(self):
        if os.path.exists(self.storage):
            try:
                with open(self.storage, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task_data) for task_data in data]
            except (json.JSONDecodeError, KeyError):
                self.tasks = []

    def _save_tasks(self):
        with open(self.storage, 'w', encoding='utf-8') as f:
            data = [task.to_dict() for task in self.tasks]
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_all_tasks(self):
        return self.tasks.copy()

    def get_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def add_task(self, title, description=""):
        new_id = max([task.id for task in self.tasks], default=0) + 1
        task = Task(new_id, title, description)
        self.tasks.append(task)
        self._save_tasks()
        self._notify_observers()
        return task

    def update_task(self, task_id, title=None, description=None):
        task = self.get_task(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            self._save_tasks()
            self._notify_observers()
            return True
        return False

    def delete_task(self, task_id):
        task = self.get_task(task_id)
        if task:
            self.tasks = [t for t in self.tasks if t.id != task_id]
            self._save_tasks()
            self._notify_observers()
            return True
        return False