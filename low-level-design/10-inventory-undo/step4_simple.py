"""The simple version: count what is on the shelf."""


class NotEnough(Exception):
    pass


class Stock:
    def __init__(self) -> None:
        self._counts: dict[str, int] = {}

    def count(self, item: str) -> int:
        return self._counts.get(item, 0)

    def add(self, item: str, how_many: int) -> None:
        if how_many < 1:
            raise ValueError("Add at least one")
        self._counts[item] = self.count(item) + how_many

    def take(self, item: str, how_many: int) -> None:
        if how_many < 1:
            raise ValueError("Take at least one")
        if how_many > self.count(item):
            raise NotEnough(f"{item}: {self.count(item)} left")
        self._counts[item] = self.count(item) - how_many


def pack_order(stock: Stock, order: dict[str, int]) -> None:
    for item, how_many in order.items():
        stock.take(item, how_many)
