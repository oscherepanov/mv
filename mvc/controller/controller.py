class TaskController:

    def __init__(self, model):
        self.model = model

    def add_task(self, title, description=""):
        return self.model.add_task(title, description)

    def update_task(self, task_id, title=None, description=None):
        return self.model.update_task(task_id, title, description)

    def delete_task(self, task_id):
        return self.model.delete_task(task_id)