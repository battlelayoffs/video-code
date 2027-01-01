"""One child class for every way to split. It looks tidy."""

from dataclasses import dataclass


@dataclass
class Expense:
    paid_by: str
    total: int
    people: list[str]


class EqualExpense(Expense):
    def shares(self) -> dict[str, int]:
        return {p: self.total // len(self.people) for p in self.people}


@dataclass
class PercentExpense(Expense):
    percents: dict[str, int]

    def shares(self) -> dict[str, int]:
        return {p: self.total * self.percents[p] // 100 for p in self.people}
