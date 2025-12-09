from abc import ABC
from typing import List, Callable, Any


class ViewModel(ABC):
    def __init__(self):
        self._property_changed_callbacks: List[Callable[[str, Any], None]] = []

    def bind_property_changed(self, callback: Callable[[str, Any], None]):
        if callback not in self._property_changed_callbacks:
            self._property_changed_callbacks.append(callback)

    def _notify_property_changed(self, property_name: str, value: Any):
        for callback in self._property_changed_callbacks:
            callback(property_name, value)