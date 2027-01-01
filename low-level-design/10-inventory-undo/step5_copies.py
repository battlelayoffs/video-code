"""Undo the obvious way: copy everything before every action."""

from step4_simple import Stock


class CopyHistory:
    def __init__(self, stock: Stock) -> None:
        self._stock = stock
        self._copies: list[dict[str, int]] = []

    def before_action(self) -> None:
        self._copies.append(dict(self._stock._counts))

    def undo(self) -> None:
        self._stock._counts = self._copies.pop()
