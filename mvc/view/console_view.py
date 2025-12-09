from mvc.view.base_view import BaseView


class ConsoleView(BaseView):
    def __init__(self, model, controller):
        self.model = model
        self.controller = controller
        self.model.add_observer(self)
        self.running = False

    def update(self):
        print("\n" + "Модель изменилась!")
        self.show_current_state()

    def run(self):
        self.running = True
        self.show_welcome_message()

        while self.running:
            try:
                self.show_main_menu()
                choice = self.get_user_input("Выберите действие")
                self.process_choice(choice)
            except KeyboardInterrupt:
                self.exit_app()
            except Exception as e:
                self.show_error(f"Произошла ошибка: {str(e)}")

    def show_welcome_message(self):
        print("\n" + "=" * 60)
        print("ДОБРО ПОЖАЛОВАТЬ В МЕНЕДЖЕР ЗАДАЧ")
        print("=" * 60)

    def show_main_menu(self):
        print("\n" + "=" * 50)
        print("ГЛАВНОЕ МЕНЮ")
        print("=" * 50)
        print("1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Редактировать задачу")
        print("4. Удалить задачу")
        print("0. Выйти")
        print("=" * 50)

    def process_choice(self, choice):
        if choice == '1':
            self.show_all_tasks()
        elif choice == '2':
            self.add_task_flow()
        elif choice == '3':
            self.edit_task_flow()
        elif choice == '4':
            self.delete_task_flow()
        elif choice == '0':
            self.exit_app()
        else:
            self.show_error("Неверный выбор. Попробуйте снова.")

    def show_all_tasks(self):
        tasks = self.model.get_all_tasks()
        self.show_tasks(tasks)

    def show_current_state(self):
        tasks = self.model.get_all_tasks()
        if tasks:
            print("ТЕКУЩЕЕ СОСТОЯНИЕ МОДЕЛИ:")
            self.show_tasks(tasks)

    def show_tasks(self, tasks):
        if not tasks:
            print("\nСписок задач пуст")
            return

        print(f"\nВАШИ ЗАДАЧИ ({len(tasks)}):")
        print("-" * 60)
        for task in tasks:
            print(f"#{task.id:2d} | {task.title}")
            if task.description:
                print(f"  {task.description}")
            print("-" * 60)

    def add_task_flow(self):
        print("\n➕ ДОБАВЛЕНИЕ НОВОЙ ЗАДАЧИ")
        title = self.get_user_input("Введите заголовок задачи")

        if not title:
            self.show_error("Заголовок задачи не может быть пустым")
            return

        description = self.get_user_input("Введите описание задачи (необязательно)")

        task = self.controller.add_task(title, description or "")
        if task:
            self.show_message(f"Задача '{task.title}' успешно добавлена!")
        else:
            self.show_error("Не удалось добавить задачу")

    def edit_task_flow(self):
        self.show_all_tasks()
        try:
            task_id = int(self.get_user_input("Введите ID задачи для редактирования"))
            task = self.model.get_task(task_id)

            if not task:
                self.show_error("Задача не найдена")
                return

            print(f"\n РЕДАКТИРОВАНИЕ ЗАДАЧИ #{task_id}")
            print(f"Текущий заголовок: {task.title}")
            print(f"Текущее описание: {task.description}")

            new_title = self.get_user_input("Введите новый заголовок (Enter - оставить текущий)")
            new_description = self.get_user_input("Введите новое описание (Enter - оставить текущее)")

            success = self.controller.update_task(
                task_id,
                title=new_title if new_title else None,
                description=new_description if new_description else None
            )

            if success:
                self.show_message("Задача успешно обновлена!")
            else:
                self.show_error("Не удалось обновить задачу")

        except ValueError:
            self.show_error("Неверный формат ID")

    def delete_task_flow(self):
        self.show_all_tasks()
        try:
            task_id = int(self.get_user_input("Введите ID задачи для удаления"))
            success = self.controller.delete_task(task_id)
            if success:
                self.show_message(f"Задача #{task_id} успешно удалена!")
            else:
                self.show_error("Задача не найдена")

        except ValueError:
            self.show_error("Неверный формат ID")

    def show_message(self, message):
        print(f"\n✅ {message}")

    def show_error(self, error_message):
        print(f"\n ОШИБКА: {error_message}")

    def get_user_input(self, prompt):
        return input(f"\n{prompt}: ").strip()

    def exit_app(self):
        self.running = False
        print("\n До свидания! Приложение закрывается.")