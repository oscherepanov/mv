from mvvm.application.interfaces.task_service import TaskService
from mvvm.presentation.view_models.view_model import ViewModel
from mvvm.utils.property import Property


class TaskViewModel(ViewModel):
    def __init__(self, task_service: TaskService):
        super().__init__()
        self.task_service = task_service

        self.tasks = Property([])
        self.selected_task = Property(None)
        self.new_task_title = Property("")
        self.new_task_description = Property("")
        self.is_loading = Property(False)
        self.error_message = Property("")

        self.editing_task_id = Property(None)
        self.editing_task_title = Property("")
        self.editing_task_description = Property("")
        self.is_editing = Property(False)

        self.load_tasks()

    def load_tasks(self):
        self.is_loading.value = True
        try:
            tasks = self.task_service.get_all_tasks()
            self.tasks.value = tasks
        except Exception as e:
            self.error_message.value = f"Ошибка загрузки: {str(e)}"
        finally:
            self.is_loading.value = False

    def add_task(self):
        if not self.new_task_title.value.strip():
            self.error_message.value = "Заголовок не может быть пустым"
            return

        self.is_loading.value = True
        self.error_message.value = ""

        try:
            self.task_service.add_task(
                self.new_task_title.value,
                self.new_task_description.value
            )

            self.new_task_title.value = ""
            self.new_task_description.value = ""

            self.load_tasks()

        except Exception as e:
            self.error_message.value = f"Ошибка добавления: {str(e)}"
        finally:
            self.is_loading.value = False

    def delete_task(self, task_id: int):
        self.is_loading.value = True
        try:
            success = self.task_service.delete_task(task_id)
            if success:
                self.load_tasks()
            else:
                self.error_message.value = "Задача не найдена"
        except Exception as e:
            self.error_message.value = f"Ошибка удаления: {str(e)}"
        finally:
            self.is_loading.value = False

    def start_editing(self, task_id: int):
        self.is_loading.value = True
        try:
            task = self.task_service.get_task(task_id)
            if task:
                self.editing_task_id.value = task_id
                self.editing_task_title.value = task.title
                self.editing_task_description.value = task.description
                self.is_editing.value = True
                self.error_message.value = ""
            else:
                self.error_message.value = "Задача не найдена"
        except Exception as e:
            self.error_message.value = f"Ошибка загрузки задачи: {str(e)}"
        finally:
            self.is_loading.value = False

    def save_editing(self):
        if not self.editing_task_title.value.strip():
            self.error_message.value = "Заголовок не может быть пустым"
            return

        self.is_loading.value = True
        self.error_message.value = ""

        try:
            success = self.task_service.update_task(
                self.editing_task_id.value,
                self.editing_task_title.value,
                self.editing_task_description.value
            )

            if success:
                self.cancel_editing()
                self.load_tasks()
                self.error_message.value = "Задача успешно обновлена!"
            else:
                self.error_message.value = "Не удалось обновить задачу"

        except Exception as e:
            self.error_message.value = f"Ошибка обновления: {str(e)}"
        finally:
            self.is_loading.value = False

    def cancel_editing(self):
        self.is_editing.value = False
        self.editing_task_id.value = None
        self.editing_task_title.value = ""
        self.editing_task_description.value = ""
        self.error_message.value = ""