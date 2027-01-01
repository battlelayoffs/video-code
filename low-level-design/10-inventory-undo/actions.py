"""Each action is an object that knows how to do itself, and take it back."""

from abc import ABC, abstractmethod

from step4_simple import Stock


class Action(ABC):
    @abstractmethod
    def do(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class Add(Action):
    def __init__(self, stock: Stock, item: str, how_many: int) -> None:
        self._stock = stock
        self._item = item
        self._how_many = how_many

    def do(self) -> None:
        self._stock.add(self._item, self._how_many)

    def undo(self) -> None:
        self._stock.take(self._item, self._how_many)


class Take(Action):
    def __init__(self, stock: Stock, item: str, how_many: int) -> None:
        self._stock = stock
        self._item = item
        self._how_many = how_many

    def do(self) -> None:
        self._stock.take(self._item, self._how_many)

    def undo(self) -> None:
        self._stock.add(self._item, self._how_many)


class AllOrNothing(Action):
    def __init__(self, actions: list[Action]) -> None:
        self._actions = actions

    def do(self) -> None:
        done: list[Action] = []
        try:
            for action in self._actions:
                action.do()
                done.append(action)
        except Exception:
            for action in reversed(done):
                action.undo()
            raise

    def undo(self) -> None:
        undone: list[Action] = []
        try:
            for action in reversed(self._actions):
                action.undo()
                undone.append(action)
        except Exception:
            for action in reversed(undone):
                action.do()
            raise
