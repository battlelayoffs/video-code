"""The final splits. The steps are written once, in the parent."""

from abc import ABC, abstractmethod


class SplitError(Exception):
    pass


class Split(ABC):
    def shares(self, total: int, people: list[str]) -> dict[str, int]:
        self.check(total, people)
        shares = {p: self.part(p, total, people) for p in people}
        left = total - sum(shares.values())
        for person in people[:left]:  # one paisa each, until it's gone
            shares[person] += 1
        return shares

    def check(self, total: int, people: list[str]) -> None:
        if not people:
            raise SplitError("Nobody to split with")

    @abstractmethod
    def part(self, person: str, total: int, people: list[str]) -> int:
        """This person's part, rounded down to a whole paisa."""


class Equal(Split):
    def part(self, person: str, total: int, people: list[str]) -> int:
        return total // len(people)


class Percent(Split):
    def __init__(self, percents: dict[str, int]) -> None:
        self._percents = percents

    def check(self, total: int, people: list[str]) -> None:
        super().check(total, people)
        if set(people) != set(self._percents):
            raise SplitError("Give one percentage for each person")
        if sum(self._percents.values()) != 100:
            raise SplitError("The percentages must add up to 100")

    def part(self, person: str, total: int, people: list[str]) -> int:
        return total * self._percents[person] // 100


class Exact(Split):
    def __init__(self, amounts: dict[str, int]) -> None:
        self._amounts = amounts

    def check(self, total: int, people: list[str]) -> None:
        super().check(total, people)
        if set(people) != set(self._amounts):
            raise SplitError("Give one amount for each person")
        if sum(self._amounts.values()) != total:
            raise SplitError("The amounts must add up to the total")

    def part(self, person: str, total: int, people: list[str]) -> int:
        return self._amounts[person]
