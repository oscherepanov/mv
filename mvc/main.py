from mvc.controller.controller import TaskController
from mvc.model.task_model import TaskModel
from mvc.view.console_view import ConsoleView


def main():
    try:
        model = TaskModel()
        controller = TaskController(model)
        view = ConsoleView(model, controller)

        view.run()

    except Exception as e:
        print(f"\nКритическая ошибка: {e}")


if __name__ == "__main__":
    main()