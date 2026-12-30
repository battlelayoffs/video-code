"""The final checker: no rules is an error, and never a yes."""

from datetime import date

from rules import Rule
from step4_simple import Driver
from step6_checker import Answer


class NoRulesError(Exception):
    """We can't say yes or no, because nobody wrote the rules."""


class DriverChecker:
    def __init__(self, rules: dict[str, list[Rule]]) -> None:
        # Our own copy, so nobody can empty a list after this check.
        self._rules = {country: tuple(rs) for country, rs in rules.items()}
        for country, country_rules in self._rules.items():
            if not country_rules:
                raise NoRulesError(f"The list for {country} is empty")

    def check(self, driver: Driver, day: date) -> Answer:
        if driver.country not in self._rules:
            raise NoRulesError(f"No rules for {driver.country}")
        reasons = []
        for rule in self._rules[driver.country]:
            problem = rule.problem(driver, day)
            if problem is not None:
                reasons.append(problem)
        return Answer(tuple(reasons))
