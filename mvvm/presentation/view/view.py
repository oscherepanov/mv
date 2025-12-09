import os
from typing import List

from mvvm.domain.entities.task import Task
from mvvm.presentation.view_models.task_view_model import TaskViewModel
from mvvm.utils.binding import Binding


class ConsoleView:
    def __init__(self, view_model: TaskViewModel):
        self.view_model = view_model
        self._setup_bindings()
        self.running = True

    def _setup_bindings(self):
        @Binding(self.view_model.tasks)
        def on_tasks_changed(tasks: List[Task]):
            print("\nСписок задач обновлен автоматически!")
            self._show_tasks(tasks)

        @Binding(self.view_model.is_loading)
        def on_loading_changed(loading: bool):
            if loading:
                print("\nЗагрузка...")

        @Binding(self.view_model.error_message)
        def on_error_changed(error: str):
            if error:
                print(f"\n{error}")

        @Binding(self.view_model.is_editing)
        def on_editing_changed(is_editing: bool):
            if is_editing:
                print("\n РЕЖИМ РЕДАКТИРОВАНИЯ АКТИВИРОВАН")
                print(f"Редактируем задачу #{self.view_model.editing_task_id.value}")
            else:
                print("\n Режим редактирования завершен")

    def _show_tasks(self, tasks: List[Task]):
        if not tasks:
            print("\n Список задач пуст")
            return

        print(f"\n ВАШИ ЗАДАЧИ ({len(tasks)}):")
        print("=" * 60)
        for task in tasks:
            print(f"#{task.id:2d} | {task.title}")
            if task.description:
                print(f"     {task.description}")
            print("-" * 60)

    def _clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def _show_main_menu(self):
        print("\n" + "=" * 50)
        print("МЕНЕДЖЕР ЗАДАЧ")
        print("=" * 50)
        print("1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Редактировать задачу")
        print("4. Удалить задачу")
        print("0. Выйти")
        print("=" * 50)

        if self.view_model.is_editing.value:
            print("Сейчас в режиме редактирования! Используйте 'save' или 'cancel'")
        print("View автоматически обновляется при изменении данных!")
        print("=" * 50)

    def _show_editing_menu(self):
        print("\n" + "=" * 50)
        print("РЕДАКТИРОВАНИЕ ЗАДАЧИ")
        print("=" * 50)
        print(f"Текущий заголовок: {self.view_model.editing_task_title.value}")
        print(f"Текущее описание: {self.view_model.editing_task_description.value}")
        print("=" * 50)
        print("1. Изменить заголовок")
        print("2. Изменить описание")
        print("3. Сохранить изменения")
        print("4. Отменить редактирование")
        print("=" * 50)

    def run(self):
        self._clear_screen()
        print("Запуск MVVM с Data Binding...")

        while self.running:
            try:
                if self.view_model.is_editing.value:
                    self._show_editing_menu()
                    self._handle_editing_menu_input()
                else:
                    self._show_main_menu()
                    self._handle_main_menu_input()

            except KeyboardInterrupt:
                self._exit_app()
            except Exception as e:
                print(f"❌ Ошибка: {str(e)}")

    def _handle_main_menu_input(self):
        choice = input("\nВыберите действие: ").strip()

        if choice == '1':
            self.view_model.load_tasks()
        elif choice == '2':
            self._add_task_flow()
        elif choice == '3':
            self._edit_task_flow()
        elif choice == '4':
            self._delete_task_flow()
        elif choice == '0':
            self._exit_app()
        else:
            print("Неверный выбор")

    def _handle_editing_menu_input(self):
        choice = input("\nВыберите действие: ").strip()

        if choice == '1':
            self._change_task_title_flow()
        elif choice == '2':
            self._change_task_description_flow()
        elif choice == '3':
            self.view_model.save_editing()
        elif choice == '4':
            self.view_model.cancel_editing()
        else:
            print("Неверный выбор")

    def _add_task_flow(self):
        print("\n➕ ДОБАВЛЕНИЕ НОВОЙ ЗАДАЧИ")

        title = input("Введите заголовок задачи: ").strip()
        if not title:
            print("Заголовок не может быть пустым")
            return

        description = input("Введите описание (необязательно): ").strip()

        self.view_model.new_task_title.value = title
        self.view_model.new_task_description.value = description
        self.view_model.add_task()

    def _edit_task_flow(self):
        print("\nРЕДАКТИРОВАНИЕ ЗАДАЧИ")

        self.view_model.load_tasks()

        task_id_input = input("Введите ID задачи для редактирования: ").strip()
        if task_id_input.isdigit():
            self.view_model.start_editing(int(task_id_input))
        else:
            print("❌ Неверный формат ID")

    def _change_task_title_flow(self):
        new_title = input("Введите новый заголовок: ").strip()
        if new_title:
            self.view_model.editing_task_title.value = new_title
            print("Заголовок обновлен")
        else:
            print("Заголовок не может быть пустым")

    def _change_task_description_flow(self):
        new_description = input("Введите новое описание: ").strip()
        self.view_model.editing_task_description.value = new_description
        print("Описание обновлено")

    def _delete_task_flow(self):
        self.view_model.load_tasks()

        task_id = input("Введите ID задачи для удаления: ").strip()
        if task_id.isdigit():
            confirm = input(f"Удалить задачу #{task_id}? (y/N): ").strip().lower()
            if confirm in ['y', 'yes', 'д', 'да']:
                self.view_model.delete_task(int(task_id))
            else:
                print("Удаление отменено")
        else:
            print("Неверный формат ID")

    def _show_task_details(self, task: Task):
        if task:
            print(f"\n ДЕТАЛИ ЗАДАЧИ #{task.id}:")
            print(f" Заголовок: {task.title}")
            print(f" Описание: {task.description}")
        else:
            print("Задача не найдена")

    def _exit_app(self):
        self.running = False
