from typing import Callable

from mvvm.utils.observable import Observable


class Binding:
    def __init__(self, observable: Observable):
        self.observable = observable

    def __call__(self, func: Callable):
        self.observable.bind(func)
        return func