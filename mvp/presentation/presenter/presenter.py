class TaskPresenter:
    def __init__(self, task_service, view):
        self.task_service = task_service
        self.view = view
        self.view.set_presenter(self)
        self.running = True

    def on_show_all_tasks(self):
        tasks = self.task_service.get_all_tasks()
        self.view.show_tasks(tasks)

    def on_add_task(self):
        title, description = self.view.get_task_input()
        try:
            task = self.task_service.add_task(title, description)
            self.view.show_message(f"Задача '{task.title}' добавлена с ID #{task.id}")
            self.on_show_all_tasks()
        except Exception as e:
            self.view.show_error(f"Не удалось добавить задачу: {str(e)}")

    def on_edit_task(self):
        self.on_show_all_tasks()

        try:
            task_id = int(self.view.get_user_input("Введите ID задачи для редактирования"))
            task = self.task_service.get_task(task_id)

            if not task:
                self.view.show_error("Задача не найдена")
                return

            self.view.show_task_details(task)

            new_title = self.view.get_user_input("Введите новый заголовок (Enter - оставить текущий)")
            new_description = self.view.get_user_input("Введите новое описание (Enter - оставить текущее)")

            success = self.task_service.update_task(
                task_id,
                title=new_title if new_title else None,
                description=new_description if new_description else None
            )

            if success:
                self.view.show_message("Задача успешно обновлена")
                self.on_show_all_tasks()
            else:
                self.view.show_error("Не удалось обновить задачу")

        except ValueError:
            self.view.show_error("Неверный формат ID")
        except Exception as e:
            self.view.show_error(f"Ошибка при редактировании: {str(e)}")

    def on_delete_task(self):
        self.on_show_all_tasks()

        try:
            task_id = int(self.view.get_user_input("Введите ID задачи для удаления"))

            confirm = self.view.get_user_input(f"Вы уверены, что хотите удалить задачу #{task_id}? (y/N)")
            if confirm.lower() not in ['y', 'yes', 'д', 'да']:
                self.view.show_message("Удаление отменено")
                return

            success = self.task_service.delete_task(task_id)

            if success:
                self.view.show_message(f"Задача #{task_id} удалена")
                self.on_show_all_tasks()
            else:
                self.view.show_error("Задача не найдена")

        except ValueError:
            self.view.show_error("Неверный формат ID")
        except Exception as e:
            self.view.show_error(f"Ошибка при удалении: {str(e)}")

    def on_search_tasks(self):
        keyword = self.view.get_user_input("Введите ключевое слово для поиска")
        tasks = self.task_service.search_tasks(keyword)
        self.view.show_tasks(tasks)

    def on_exit(self):
        self.running = False
        self.view.show_message("До свидания! Приложение закрывается.")

    def run(self):
        self.view.run()