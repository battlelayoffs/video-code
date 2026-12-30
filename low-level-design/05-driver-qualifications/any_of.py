"""If they ask: "one document OR another". One more rule, nothing else changes."""

from datetime import date

from rules import Rule
from step4_simple import Driver


class AnyOf(Rule):
    def __init__(self, first: Rule, second: Rule) -> None:
        self._first = first
        self._second = second

    def problem(self, driver: Driver, day: date) -> str | None:
        first = self._first.problem(driver, day)
        second = self._second.problem(driver, day)
        if first is None or second is None:
            return None
        return f"{first}, and {second}"
