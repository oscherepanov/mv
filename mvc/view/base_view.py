from abc import ABC, abstractmethod

from mvc.util.observer import Observer


class BaseView(Observer):
    @abstractmethod
    def show_main_menu(self):
        pass

    @abstractmethod
    def show_tasks(self, tasks):
        pass