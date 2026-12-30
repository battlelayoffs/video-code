"""Rules that give a reason. Each one answers: what is the problem, if any?"""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date

from step4_simple import Document, Driver


class Rule(ABC):
    @abstractmethod
    def problem(self, driver: Driver, day: date) -> str | None:
        """The reason this driver can't drive, or None if this rule is fine."""


class HasValid(Rule):
    def __init__(self, document: Document) -> None:
        self._document = document

    def problem(self, driver: Driver, day: date) -> str | None:
        name = self._document.value
        last = driver.last_day.get(self._document)
        if last is None:
            return f"no {name}"
        if day > last:
            return f"{name} ran out on {last}"
        return None


class MinimumAge(Rule):
    def __init__(self, years: int) -> None:
        self._years = years

    def problem(self, driver: Driver, day: date) -> str | None:
        if driver.age_on(day) < self._years:
            return f"under {self._years}"
        return None


class Suspensions(ABC):
    """What our rule needs to know, in our words. Others plug in to this."""

    @abstractmethod
    def is_suspended(self, driver_id: str) -> bool: ...


class NotSuspended(Rule):
    def __init__(self, suspensions: Suspensions) -> None:
        self._suspensions = suspensions

    def problem(self, driver: Driver, day: date) -> str | None:
        if self._suspensions.is_suspended(driver.driver_id):
            return "suspended"
        return None
