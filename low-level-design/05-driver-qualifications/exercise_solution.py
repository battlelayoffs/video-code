"""Who can drive today, but not a week from today? No class is edited."""

from datetime import date, timedelta

from driver_checker import DriverChecker
from step4_simple import Driver


def about_to_stop(
    checker: DriverChecker, drivers: list[Driver], today: date, days: int = 7
) -> dict[str, tuple[str, ...]]:
    # The day is an input, so we can ask about a day that isn't here yet.
    # Checking only the last day is enough here: a document that has run out
    # stays run out, and nobody gets younger.
    later = today + timedelta(days=days)
    found = {}
    for driver in drivers:
        if not checker.check(driver, today).allowed:
            continue  # already stopped, so don't ask about next week
        answer = checker.check(driver, later)
        if not answer.allowed:
            found[driver.driver_id] = answer.reasons
    return found
