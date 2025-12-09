from typing import Any, Callable, List
from abc import ABC, abstractmethod


class Observable(ABC):
    @abstractmethod
    def bind(self, callback: Callable[[Any], None]):
        pass

    @abstractmethod
    def unbind(self, callback: Callable[[Any], None]):
        pass
