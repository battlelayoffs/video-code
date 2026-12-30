"""Find an item by its title, in one step, and count its likes."""

from errors import PlayerError


class NotFoundError(PlayerError):
    """No item has this title."""


class Library:
    def __init__(self) -> None:
        self._items = {}
        self._likes = {}

    def add(self, item) -> None:
        self._items[item.title] = item
        self._likes[item.title] = 0

    def find(self, title: str):
        if title not in self._items:
            raise NotFoundError(title)
        return self._items[title]

    def like(self, title: str) -> int:
        self.find(title)  # stops here if the title isn't there
        self._likes[title] = self._likes[title] + 1
        return self._likes[title]
