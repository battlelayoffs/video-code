"""The first checker. It has the bug from the start of the video."""

from dataclasses import dataclass
from datetime import date

from rules import Rule
from step4_simple import Driver


@dataclass(frozen=True)
class Answer:
    reasons: tuple[str, ...]

    @property
    def allowed(self) -> bool:
        return not self.reasons


class DriverChecker:
    def __init__(self, rules: dict[str, list[Rule]]) -> None:
        self._rules = rules

    def check(self, driver: Driver, day: date) -> Answer:
        reasons = []
        for rule in self._rules.get(driver.country, []):
            problem = rule.problem(driver, day)
            if problem is not None:
                reasons.append(problem)
        return Answer(tuple(reasons))
