"""Creates the real objects. Only one line knows which plug we use."""

from country_rules import country_rules
from hr_system import HrSystem
from step6_checker import DriverChecker
from step6_suspensions import HrSuspensions, SuspendedSet


def checker_for_tests() -> DriverChecker:
    suspensions = SuspendedSet(set())
    return DriverChecker(country_rules(suspensions))


def checker_for_real() -> DriverChecker:
    suspensions = HrSuspensions(HrSystem())
    return DriverChecker(country_rules(suspensions))
