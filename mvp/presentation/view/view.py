class ConsoleTaskView:
    def __init__(self):
        self.presenter = None

    def set_presenter(self, presenter):
        self.presenter = presenter

    def show_main_menu(self):
        print("\n" + "=" * 50)
        print("МЕНЕДЖЕР ЗАДАЧ")
        print("=" * 50)
        print("1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Редактировать задачу")
        print("4. Удалить задачу")
        print("0. Выйти")
        print("=" * 50)

    def show_tasks(self, tasks):
        if not tasks:
            print("\n Список задач пуст")
            return

        print(f"\nВАШИ ЗАДАЧИ ({len(tasks)}):")
        print("-" * 60)
        for task in tasks:
            print(f"#{task.id:2d} | {task.title}")
            if task.description:
                print(f"     {task.description}")
            print("-" * 60)

    def show_task_details(self, task):
        if task:
            print(f"\nДЕТАЛИ ЗАДАЧИ #{task.id}:")
            print(f"   Заголовок: {task.title}")
            print(f"   Описание: {task.description}")
        else:
            print(" Задача не найдена")

    def show_message(self, message):
        print(f"\nℹ️  {message}")

    def show_error(self, error_message):
        print(f"\n ОШИБКА: {error_message}")

    def get_user_input(self, prompt):
        return input(f"\n{prompt}: ").strip()

    def get_task_input(self):
        title = self.get_user_input("Введите заголовок задачи")
        if not title:
            return None, None
        description = self.get_user_input("Введите описание задачи (необязательно)")
        return title, description or ""

    def clear_screen(self):
        print("\n" * 3)

    def run(self):
        if not self.presenter:
            raise Exception("Presenter not set!")

        self.clear_screen()
        self.show_message("Добро пожаловать в Менеджер Задач!")

        running = True
        while running:
            try:
                self.show_main_menu()
                choice = self.get_user_input("Выберите действие")

                if choice == '1':
                    self.presenter.on_show_all_tasks()
                elif choice == '2':
                    self.presenter.on_add_task()
                elif choice == '3':
                    self.presenter.on_edit_task()
                elif choice == '4':
                    self.presenter.on_delete_task()
                elif choice == '0':
                    self.presenter.on_exit()
                    running = False
                else:
                    self.show_error("Неверный выбор")

            except KeyboardInterrupt:
                self.presenter.on_exit()
                running = False
            except Exception as e:
                self.show_error(f"Произошла ошибка: {str(e)}")