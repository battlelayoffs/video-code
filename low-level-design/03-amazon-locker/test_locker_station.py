"""Run: python -m unittest   (from this folder, nothing to install)"""

import unittest
from unittest.mock import patch

import exercise_solution as exercise
import locker_station as final
import step4_screens
import step4_simple as step4
import step5_returns as step5
import step6_clock
import step6_driver
from fake_clock import FakeClock
from screens import customer_screen, driver_screen


def build(module, *sizes, **options):
    lockers = [
        module.Locker(f"{size}{i}", module.Size[size])
        for i, size in enumerate(sizes, 1)
    ]
    return module.LockerStation(lockers, **options), lockers


def parcel(module, name="P1", size="SMALL"):
    return module.Parcel(name, module.Size[size])


class SharedRules:
    """What we agreed in step 1, checked on every version."""

    def test_store_then_pick_up(self):
        station, (locker,) = build(self.m, "SMALL")
        p1 = parcel(self.m)
        code = station.deposit(p1)
        self.assertRegex(code, r"^\d{6}$")
        self.assertFalse(locker.is_free)
        self.assertIs(station.pick_up(code), p1)
        self.assertTrue(locker.is_free)

    def test_smallest_free_locker_that_fits(self):
        station, (large, small, medium) = build(
            self.m, "LARGE", "SMALL", "MEDIUM"
        )
        station.deposit(parcel(self.m, "P1"))
        self.assertFalse(small.is_free)
        self.assertTrue(medium.is_free and large.is_free)
        station.deposit(parcel(self.m, "P2"))
        self.assertFalse(medium.is_free)
        self.assertTrue(large.is_free)

    def test_nothing_fits(self):
        station, _ = build(self.m, "SMALL")
        with self.assertRaises(self.m.NoLockerError):
            station.deposit(parcel(self.m, size="LARGE"))

    def test_a_code_works_once(self):
        station, _ = build(self.m, "SMALL")
        code = station.deposit(parcel(self.m))
        station.pick_up(code)
        for bad in (code, "nope"):
            with self.assertRaises(self.m.WrongCodeError):
                station.pick_up(bad)

    def test_a_locker_protects_itself(self):
        locker = self.m.Locker("S1", self.m.Size.SMALL)
        extra = () if self.m is step4 else (FakeClock()(),)
        with self.assertRaises(self.m.LockerError):
            locker.empty()
        locker.store(parcel(self.m), *extra)
        with self.assertRaises(self.m.LockerError):
            locker.store(parcel(self.m, "P2"), *extra)
        self.assertEqual(locker.parcel.parcel_id, "P1")


class Step4(SharedRules, unittest.TestCase):
    m = step4

    def test_same_code_twice_loses_the_first_parcel(self):
        with patch.object(step4, "random_code", lambda: "042917"):
            station, (one, two) = build(step4, "SMALL", "SMALL")
            station.deposit(parcel(step4, "P1"))
            station.deposit(parcel(step4, "P2"))
        self.assertEqual(station.pick_up("042917").parcel_id, "P2")
        with self.assertRaises(step4.WrongCodeError):
            station.pick_up("042917")
        self.assertEqual(one.parcel.parcel_id, "P1")

    def test_the_run_in_step4_main(self):
        station, (large, small, medium) = build(
            step4, "LARGE", "SMALL", "MEDIUM"
        )
        code = station.deposit(parcel(step4, "P1", "MEDIUM"))
        self.assertFalse(medium.is_free)
        drive, collect = step4_screens.driver_screen, step4_screens.customer_screen
        self.assertIn("Stored", drive(station, parcel(step4, "P2")))
        self.assertIn("Stored", drive(station, parcel(step4, "P3")))
        self.assertEqual(large.parcel.parcel_id, "P3")
        p4 = parcel(step4, "P4", "MEDIUM")
        self.assertIn("next station", drive(station, p4))
        self.assertEqual(collect(station, code), "Door open. Take P1.")
        self.assertIn("Wrong code", collect(station, code))


class Step5(SharedRules, unittest.TestCase):
    m = step5

    def test_nothing_goes_back_today(self):
        station, _ = build(step5, "SMALL")
        station.deposit(parcel(step5))
        self.assertEqual(station.return_expired(), [])

    def test_the_clock_can_be_swapped_from_outside(self):
        clock = FakeClock()
        with patch.object(step5, "utc_now", clock):
            station, _ = build(step5, "SMALL")
            station.deposit(parcel(step5))
            clock.forward(days=4)
            self.assertEqual(len(station.return_expired()), 1)


class Step6Clock(SharedRules, unittest.TestCase):
    m = step6_clock

    def test_it_frees_a_locker_nobody_has_emptied(self):
        clock = FakeClock()
        station, (locker,) = build(step6_clock, "SMALL", clock=clock)
        station.deposit(parcel(step4, "P1"))
        clock.forward(days=4)
        station.return_expired()  # a nightly job: no driver is there
        self.assertTrue(locker.is_free)  # but P1 is behind the door
        station.deposit(parcel(step4, "P2"))

    def test_before_the_nightly_job_a_late_code_still_works(self):
        clock = FakeClock()
        station, _ = build(step6_clock, "SMALL", clock=clock)
        code = station.deposit(parcel(step4))
        clock.forward(days=4)
        self.assertEqual(station.pick_up(code).parcel_id, "P1")


class TimeRules:
    """The three-day rule, on both versions that get it right."""

    def setUp(self):
        self.clock = FakeClock()

    def test_exactly_three_days_still_works(self):
        station, _ = build(self.m, "SMALL", clock=self.clock)
        code = station.deposit(parcel(self.m))
        self.clock.forward(days=3)
        self.assertIsNone(station.take_next_expired())
        self.assertEqual(station.pick_up(code).parcel_id, "P1")

    def test_one_second_later_does_not(self):
        station, (locker,) = build(self.m, "SMALL", clock=self.clock)
        code = station.deposit(parcel(self.m))
        self.clock.forward(days=3, seconds=1)
        with self.assertRaises(self.m.ExpiredCodeError):
            station.pick_up(code)
        self.assertFalse(locker.is_free)

    def test_the_locker_stays_full_until_the_driver_empties_it(self):
        station, (locker,) = build(self.m, "SMALL", clock=self.clock)
        station.deposit(parcel(self.m, "P1"))
        self.clock.forward(days=4)
        self.assertFalse(locker.is_free)
        with self.assertRaises(self.m.NoLockerError):
            station.deposit(parcel(self.m, "P2"))
        self.assertEqual(station.take_next_expired().parcel_id, "P1")
        station.deposit(parcel(self.m, "P2"))

    def test_the_old_code_is_forgotten_when_the_driver_takes_it(self):
        station, _ = build(self.m, "SMALL", clock=self.clock)
        old = station.deposit(parcel(self.m, "P1"))
        self.clock.forward(days=4)
        station.take_next_expired()
        with self.assertRaises(self.m.WrongCodeError):
            station.pick_up(old)

    def test_one_door_at_a_time_and_only_late_parcels(self):
        station, _ = build(
            self.m, "SMALL", "SMALL", "SMALL", clock=self.clock
        )
        station.deposit(parcel(self.m, "P1"))
        station.deposit(parcel(self.m, "P2"))
        self.clock.forward(days=2)
        station.deposit(parcel(self.m, "P3"))
        self.clock.forward(days=2)
        taken = [station.take_next_expired().parcel_id for _ in range(2)]
        self.assertEqual(taken, ["P1", "P2"])
        self.assertIsNone(station.take_next_expired())

    def test_a_reused_locker_starts_a_new_wait(self):
        station, _ = build(self.m, "SMALL", clock=self.clock)
        station.pick_up(station.deposit(parcel(self.m, "P1")))
        self.clock.forward(days=4)
        station.deposit(parcel(self.m, "P2"))
        self.assertIsNone(station.take_next_expired())


class Step6Driver(TimeRules, SharedRules, unittest.TestCase):
    m = step6_driver


class Final(TimeRules, SharedRules, unittest.TestCase):
    m = final

    def test_a_used_code_is_not_given_twice(self):
        codes = iter(["042917", "042917", "000008"])
        station, _ = build(
            final, "SMALL", "SMALL", new_code=lambda: next(codes)
        )
        self.assertEqual(station.deposit(parcel(final, "P1")), "042917")
        self.assertEqual(station.deposit(parcel(final, "P2")), "000008")

    def test_a_failed_deposit_changes_nothing(self):
        station, (one, two) = build(
            final, "SMALL", "SMALL", new_code=lambda: "042917"
        )
        station.deposit(parcel(final, "P1"))
        with self.assertRaisesRegex(final.LockerError, "unused code"):
            station.deposit(parcel(final, "P2"))
        self.assertTrue(two.is_free)

    def test_codes_keep_their_zeros(self):
        with patch.object(final.secrets, "randbelow", lambda _: 42):
            self.assertEqual(final.random_code(), "000042")

    def test_screens_choose_the_words(self):
        clock = FakeClock()
        station, _ = build(
            final, "SMALL", clock=clock, new_code=lambda: "042917"
        )
        self.assertIn("Stored", driver_screen(station, parcel(final)))
        self.assertIn("No locker", driver_screen(station, parcel(final)))
        self.assertIn("Wrong code", customer_screen(station, "1"))
        clock.forward(days=4)
        self.assertIn("Too late", customer_screen(station, "042917"))
        station.take_next_expired()
        self.assertIn("Stored", driver_screen(station, parcel(final, "P2")))
        self.assertIn("Take P2", customer_screen(station, "042917"))

    def test_screens_catch_the_general_error(self):
        station, _ = build(
            final, "SMALL", "SMALL", new_code=lambda: "042917"
        )
        driver_screen(station, parcel(final))
        self.assertIn("Call support", driver_screen(station, parcel(final)))


class Exercise(unittest.TestCase):
    def setUp(self):
        self.clock = FakeClock()
        station, _ = build(
            final, "SMALL", clock=self.clock, new_code=lambda: "042917"
        )
        station.deposit(parcel(final))
        self.keypad = exercise.Keypad(station, self.clock)

    def wrong(self, times):
        for _ in range(times):
            with self.assertRaises(final.WrongCodeError):
                self.keypad.enter("111111")

    def test_three_wrong_codes_block_even_the_right_one(self):
        self.wrong(3)
        self.clock.forward(minutes=4, seconds=59)
        with self.assertRaises(exercise.KeypadBlockedError):
            self.keypad.enter("042917")
        self.clock.forward(seconds=1)
        self.assertEqual(self.keypad.enter("042917").parcel_id, "P1")

    def test_two_wrong_codes_do_not_block(self):
        self.wrong(2)
        self.assertEqual(self.keypad.enter("042917").parcel_id, "P1")

    def test_a_pickup_sets_the_count_back_to_zero(self):
        self.wrong(2)
        self.keypad.enter("042917")
        self.wrong(2)
        self.keypad._station.deposit(parcel(final, "P2"))
        self.assertEqual(self.keypad.enter("042917").parcel_id, "P2")

    def test_an_expired_code_does_not_count_or_reset(self):
        self.wrong(2)
        self.clock.forward(days=4)
        with self.assertRaises(final.ExpiredCodeError):
            self.keypad.enter("042917")
        with self.assertRaises(final.ExpiredCodeError):  # not blocked
            self.keypad.enter("042917")
        self.wrong(1)  # the third wrong code
        with self.assertRaises(exercise.KeypadBlockedError):
            self.keypad.enter("042917")

    def test_a_fresh_count_after_the_block(self):
        self.wrong(3)
        self.clock.forward(minutes=5)
        self.wrong(2)
        self.assertEqual(self.keypad.enter("042917").parcel_id, "P1")


if __name__ == "__main__":
    unittest.main()
