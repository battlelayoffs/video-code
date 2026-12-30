"""The practice answer: count how often each title comes up. No old class is edited."""


class PlayCounter:
    def __init__(self) -> None:
        self._counts = {}

    def count(self, title: str) -> int:
        if title not in self._counts:
            return 0
        return self._counts[title]

    def hear(self, title: str) -> None:
        self._counts[title] = self.count(title) + 1
