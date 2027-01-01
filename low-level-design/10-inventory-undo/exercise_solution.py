"""Practice answer: a stock count that can be taken back."""

from actions import Action
from step4_simple import Stock


class SetCount(Action):
    def __init__(self, stock: Stock, item: str, counted: int) -> None:
        if counted < 0:
            raise ValueError("A count can't be below zero")
        self._stock = stock
        self._item = item
        self._counted = counted
        self._change = 0

    def do(self) -> None:
        # The new number alone can't be undone. So remember the difference.
        self._change = self._counted - self._stock.count(self._item)
        self._apply(self._change)

    def undo(self) -> None:
        self._apply(-self._change)

    def _apply(self, change: int) -> None:
        if change > 0:
            self._stock.add(self._item, change)
        elif change < 0:
            self._stock.take(self._item, -change)
