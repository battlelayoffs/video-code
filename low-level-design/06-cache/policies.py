"""Who has to leave when the cache is full?"""

from abc import ABC, abstractmethod
from collections import OrderedDict


class EvictionPolicy(ABC):
    @abstractmethod
    def added(self, key: str) -> None: ...

    @abstractmethod
    def used(self, key: str) -> None: ...

    @abstractmethod
    def removed(self, key: str) -> None: ...

    @abstractmethod
    def victim(self) -> str:
        """The key that has to leave. Only asked when there is one."""


class FrontLeaves(EvictionPolicy):
    """A queue of keys. Whoever is at the front has to leave."""

    def __init__(self) -> None:
        self._queue: OrderedDict[str, None] = OrderedDict()

    def added(self, key: str) -> None:
        self._queue[key] = None

    def removed(self, key: str) -> None:
        del self._queue[key]

    def victim(self) -> str:
        return next(iter(self._queue))


class FirstIn(FrontLeaves):
    def used(self, key: str) -> None:
        pass  # being read doesn't change your place


class LeastRecent(FrontLeaves):
    def used(self, key: str) -> None:
        del self._queue[key]
        self._queue[key] = None  # to the back of the queue
