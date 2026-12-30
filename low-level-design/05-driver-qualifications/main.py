"""The driver from the start of the video, before and after the fix."""

import step6_checker
from country_rules import country_rules
from driver_checker import DriverChecker, NoRulesError
from samples import TODAY, TWELVE
from step6_suspensions import SuspendedSet

if __name__ == "__main__":
    rules = country_rules(SuspendedSet(set()))
    print("Age:", TWELVE.age_on(TODAY), " Documents:", len(TWELVE.last_day))
    before = step6_checker.DriverChecker(rules).check(TWELVE, TODAY)
    print("Before: allowed =", before.allowed)
    try:
        DriverChecker(rules).check(TWELVE, TODAY)
    except NoRulesError as error:
        print("After: ", error)
