"""Ways to split, each written on its own. Two have the same bug (step 7)."""

from abc import ABC, abstractmethod


class Split(ABC):
    @abstractmethod
    def shares(self, total: int, people: list[str]) -> dict[str, int]: ...


class Equal(Split):
    def shares(self, total: int, people: list[str]) -> dict[str, int]:
        return {p: total // len(people) for p in people}


class Percent(Split):
    def __init__(self, percents: dict[str, int]) -> None:
        self._percents = percents

    def shares(self, total: int, people: list[str]) -> dict[str, int]:
        return {p: total * self._percents[p] // 100 for p in people}
