from mvvm.application.service.task_service import TaskServiceImp
from mvvm.data_layer.task_repository_imp import TaskRepositoryImp
from mvvm.presentation.view_models.task_view_model import TaskViewModel
from mvvm.presentation.view.view import ConsoleView


def main():
    try:
        repository = TaskRepositoryImp()
        service = TaskServiceImp(repository)
        view_model = TaskViewModel(service)
        view = ConsoleView(view_model)

        view.run()

    except KeyboardInterrupt:
        print("\n\nПриложение прервано пользователем")
    except Exception as e:
        print(f"\nКритическая ошибка: {e}")


if __name__ == "__main__":
    main()