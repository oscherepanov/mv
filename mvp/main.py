from mvp.application.service.task_service import TaskServiceImp
from mvp.data_layer.task_repository_imp import TaskRepositoryImp
from mvp.presentation.presenter.presenter import TaskPresenter
from mvp.presentation.view.view import ConsoleTaskView


def main():
    try:
        print("Запуск приложения с архитектурой MVP")

        repository = TaskRepositoryImp()
        service = TaskServiceImp(repository)
        view = ConsoleTaskView()
        presenter = TaskPresenter(service, view)

        presenter.run()

    except KeyboardInterrupt:
        print("\n\nПриложение прервано пользователем")
    except Exception as e:
        print(f"\n Критическая ошибка: {e}")


if __name__ == "__main__":
    main()