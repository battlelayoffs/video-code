"""Run: python -m unittest   (from this folder, nothing to install)"""

import itertools
import random
import unittest
from dataclasses import replace
from datetime import date, timedelta
from unittest.mock import patch

import step5_changes
import step6_checker
import step6_suspensions
from any_of import AnyOf
from country_rules import country_rules
from driver_checker import DriverChecker, NoRulesError
from exercise_solution import about_to_stop
from hr_system import HrSystem
from rules import HasValid, MinimumAge, NotSuspended
from samples import GOOD, LATER, NINETEEN, TODAY, TWELVE, TWO_PROBLEMS
from step4_simple import Document, Driver, can_drive
from step6_objects import checker_for_real, checker_for_tests
from step6_suspensions import SuspendedSet
from suspensions import HrSuspensions

RULES = country_rules(SuspendedSet(set()))
CHECKER = DriverChecker(RULES)
FIRST = step6_checker.DriverChecker(RULES)


class FakeHr(HrSystem):
    def __init__(self, suspended=()):
        self.suspended = suspended

    def fetch_status(self, driver_id):
        return "SUSPENDED" if driver_id in self.suspended else "ACTIVE"


def random_driver(rng, countries=("India", "Germany", "UK")):
    documents = {
        d: TODAY + timedelta(days=rng.randint(-2, 2))
        for d in Document if rng.random() < 0.7
    }
    born = date(TODAY.year - rng.randint(16, 23), rng.randint(1, 12), rng.randint(1, 28))
    return Driver("R", rng.choice(countries), born, documents)


class Hook(unittest.TestCase):
    def test_twelve_years_old_and_no_documents(self):
        self.assertEqual(TWELVE.age_on(TODAY), 12)
        self.assertEqual(TWELVE.last_day, {})

    def test_simple_version_says_yes(self):
        self.assertTrue(can_drive(TWELVE, TODAY))

    def test_first_checker_says_yes_with_no_reasons(self):
        self.assertTrue(FIRST.check(TWELVE, TODAY).allowed)

    def test_python_agrees_about_nothing(self):
        self.assertTrue(all([]))

    def test_final_checker_refuses_to_answer(self):
        with self.assertRaises(NoRulesError):
            CHECKER.check(TWELVE, TODAY)

    def test_a_spelling_mistake_did_the_same(self):
        typo = replace(TWELVE, country="india")
        self.assertTrue(FIRST.check(typo, TODAY).allowed)
        with self.assertRaises(NoRulesError):
            CHECKER.check(typo, TODAY)

    def test_empty_list_is_refused_at_the_start(self):
        with self.assertRaises(NoRulesError):
            DriverChecker({**RULES, "France": []})

    def test_a_list_emptied_later_changes_nothing(self):
        rules = country_rules(SuspendedSet(set()))
        checker = DriverChecker(rules)
        rules["Germany"].clear()
        rules["France"] = []
        self.assertEqual(len(checker.check(TWO_PROBLEMS, TODAY).reasons), 2)
        with self.assertRaises(NoRulesError):
            checker.check(TWELVE, TODAY)


class Dates(unittest.TestCase):
    def test_last_day_still_counts(self):
        driver = replace(GOOD, last_day={**GOOD.last_day, Document.LICENCE: TODAY})
        self.assertTrue(CHECKER.check(driver, TODAY).allowed)
        self.assertFalse(CHECKER.check(driver, TODAY + timedelta(days=1)).allowed)

    def test_age_changes_on_the_birthday(self):
        rule, driver = MinimumAge(20), replace(GOOD, born=date(2007, 1, 11))
        self.assertEqual(rule.problem(driver, date(2027, 1, 10)), "under 20")
        self.assertIsNone(rule.problem(driver, date(2027, 1, 11)))

    def test_born_on_29_february(self):
        driver = replace(GOOD, born=date(2004, 2, 29))
        self.assertEqual(driver.age_on(date(2025, 2, 28)), 20)
        self.assertEqual(driver.age_on(date(2025, 3, 1)), 21)


class Reasons(unittest.TestCase):
    def test_every_reason_is_listed(self):
        self.assertEqual(
            CHECKER.check(TWO_PROBLEMS, TODAY).reasons,
            ("driving licence ran out on 2027-01-10", "no safety training"),
        )

    def test_missing_and_run_out_are_different(self):
        rule = HasValid(Document.LICENCE)
        self.assertEqual(rule.problem(TWELVE, TODAY), "no driving licence")
        self.assertIn("ran out", rule.problem(TWO_PROBLEMS, TODAY))

    def test_uk_minimum_age(self):
        self.assertEqual(CHECKER.check(NINETEEN, TODAY).reasons, ("under 21",))

    def test_same_driver_two_countries(self):
        self.assertTrue(CHECKER.check(replace(NINETEEN, country="Germany"), TODAY).allowed)
        self.assertFalse(CHECKER.check(NINETEEN, TODAY).allowed)


class OneOrTheOther(unittest.TestCase):
    RULE = AnyOf(HasValid(Document.LICENCE), HasValid(Document.SAFETY))

    def test_one_is_enough(self):
        for document in (Document.LICENCE, Document.SAFETY):
            driver = replace(GOOD, last_day={document: LATER})
            self.assertIsNone(self.RULE.problem(driver, TODAY))

    def test_neither_gives_both_reasons_through_the_same_checker(self):
        checker = DriverChecker({"France": [self.RULE]})
        self.assertEqual(checker.check(TWELVE, TODAY).reasons,
                         ("no driving licence, and no safety training",))


class Suspended(unittest.TestCase):
    def test_set_and_hr_give_the_same_answer(self):
        for source in (SuspendedSet({"D1"}), HrSuspensions(FakeHr({"D1"})),
                       step6_suspensions.HrSuspensions(FakeHr({"D1"}))):
            checker = DriverChecker(country_rules(source))
            self.assertEqual(checker.check(GOOD, TODAY).reasons, ("suspended",))

    def test_not_suspended(self):
        self.assertIsNone(NotSuspended(SuspendedSet({"D9"})).problem(GOOD, TODAY))

    def test_obvious_way_needs_the_hr_system(self):
        with self.assertRaises(ConnectionError):
            step5_changes.why_not(GOOD, TODAY)

    def test_hr_system_down_is_never_a_yes(self):
        checker = DriverChecker(country_rules(HrSuspensions(HrSystem())))
        with self.assertRaises(ConnectionError):
            checker.check(GOOD, TODAY)

    def test_a_new_word_from_hr_is_never_a_yes(self):
        with patch.object(HrSystem, "fetch_status", lambda self, i: "ON_HOLD"):
            # The obvious way lets the suspended driver through.
            self.assertEqual(step5_changes.why_not(GOOD, TODAY), [])
            # So does the first plug.
            first = step6_suspensions.HrSuspensions(HrSystem())
            self.assertTrue(DriverChecker(country_rules(first)).check(GOOD, TODAY).allowed)
            checker = DriverChecker(country_rules(HrSuspensions(HrSystem())))
            with self.assertRaises(ValueError):
                checker.check(GOOD, TODAY)

    def test_only_the_plug_differs(self):
        self.assertTrue(checker_for_tests().check(GOOD, TODAY).allowed)
        with self.assertRaises(ConnectionError):
            checker_for_real().check(GOOD, TODAY)


class ManyDrivers(unittest.TestCase):
    def test_all_versions_agree_where_rules_exist(self):
        rng = random.Random(37)
        with patch.object(HrSystem, "fetch_status", lambda self, i: "ACTIVE"):
            for _ in range(3000):
                driver = random_driver(rng)
                answer = CHECKER.check(driver, TODAY)
                self.assertEqual(answer, FIRST.check(driver, TODAY))
                old = step5_changes.why_not(driver, TODAY)
                self.assertEqual(len(answer.reasons), len(old))
                if driver.country != "UK":
                    self.assertEqual(answer.allowed, can_drive(driver, TODAY))

    def test_order_of_rules_never_changes_the_answer(self):
        rng = random.Random(5)
        for _ in range(100):
            driver = random_driver(rng)
            answers = {
                frozenset(DriverChecker({driver.country: list(order)})
                          .check(driver, TODAY).reasons)
                for order in itertools.permutations(RULES[driver.country])
            }
            self.assertEqual(len(answers), 1)


class Exercise(unittest.TestCase):
    def test_only_drivers_who_are_about_to_stop(self):
        soon = replace(GOOD, driver_id="D5",
                       last_day={**GOOD.last_day, Document.LICENCE: date(2027, 1, 15)})
        self.assertEqual(
            about_to_stop(CHECKER, [GOOD, TWO_PROBLEMS, soon], TODAY),
            {"D5": ("driving licence ran out on 2027-01-15",)},
        )

    def test_never_asks_hr_more_than_it_must(self):
        hr = FakeHr()
        asked = []
        hr.fetch_status = lambda i: asked.append(i) or "ACTIVE"
        checker = DriverChecker(country_rules(HrSuspensions(hr)))
        soon = replace(GOOD, driver_id="D5",
                       last_day={**GOOD.last_day, Document.LICENCE: TODAY})
        about_to_stop(checker, [TWO_PROBLEMS, soon], TODAY)
        self.assertEqual(asked, ["D2", "D5", "D5"])

    def test_edges_of_the_week(self):
        def runs_out(day):
            driver = replace(GOOD, last_day={**GOOD.last_day, Document.LICENCE: day})
            return bool(about_to_stop(CHECKER, [driver], TODAY))
        self.assertTrue(runs_out(TODAY + timedelta(days=6)))
        self.assertFalse(runs_out(TODAY + timedelta(days=7)))

    def test_last_day_alone_is_enough(self):
        rng = random.Random(11)
        for _ in range(1000):
            driver = random_driver(rng)
            if CHECKER.check(driver, TODAY).allowed:
                any_day = any(
                    not CHECKER.check(driver, TODAY + timedelta(days=n)).allowed
                    for n in range(1, 8)
                )
                self.assertEqual(any_day, bool(about_to_stop(CHECKER, [driver], TODAY)))


if __name__ == "__main__":
    unittest.main()
