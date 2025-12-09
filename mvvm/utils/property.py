from typing import Any, List, Callable

from mvvm.utils.observable import Observable


class Property(Observable):
    def __init__(self, initial_value: Any = None):
        self._value = initial_value
        self._callbacks: List[Callable[[Any], None]] = []

    @property
    def value(self) -> Any:
        return self._value

    @value.setter
    def value(self, new_value: Any):
        if self._value != new_value:
            self._value = new_value
            self._notify_observers()

    def bind(self, callback: Callable[[Any], None]):
        if callback not in self._callbacks:
            self._callbacks.append(callback)

    def unbind(self, callback: Callable[[Any], None]):
        if callback in self._callbacks:
            self._callbacks.remove(callback)

    def _notify_observers(self):
        for callback in self._callbacks:
            callback(self._value)

    def __str__(self):
        return str(self._value)
