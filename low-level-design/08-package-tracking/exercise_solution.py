"""Practice answer: only pass on the moves that are worth paying for."""

from listeners import Listener, Moved
from step4_simple import Status


class OnlyWhen(Listener):
    def __init__(self, inner: Listener, statuses: set[Status]) -> None:
        self._inner = inner
        self._statuses = statuses

    def heard(self, moved: Moved) -> None:
        if moved.new in self._statuses:
            self._inner.heard(moved)
