from samples import GOOD, NINETEEN, TODAY, TWO_PROBLEMS
from step6_objects import checker_for_tests

checker = checker_for_tests()
for driver in (GOOD, TWO_PROBLEMS, NINETEEN):
    answer = checker.check(driver, TODAY)
    print(driver.driver_id, answer.allowed, *answer.reasons, sep=" | ")
