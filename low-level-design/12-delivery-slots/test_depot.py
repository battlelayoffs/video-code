"""Run: python -m unittest   (from this folder, nothing to install)"""

import itertools
import random
import unittest
from datetime import timedelta

import depot
import step6_depot
from clock import at
from exercise_solution import free_time
from step4_simple import SimpleVan
from step6_depot import Closed, NoVan
from time_slot import TimeSlot

NONE = timedelta(0)


def slot(start, end):
    return TimeSlot(at(start), at(end))


class Hook(unittest.TestCase):
    def test_simple_version_books_two_parcels_at_once(self):
        van = SimpleVan()
        self.assertTrue(van.book(at("10:00"), at("11:00")))
        self.assertTrue(van.book(at("9:00"), at("12:00")))

    def test_it_also_books_the_same_slot_twice(self):
        van = SimpleVan()
        self.assertTrue(van.book(at("10:00"), at("11:00")))
        self.assertTrue(van.book(at("10:00"), at("11:00")))


class Slots(unittest.TestCase):
    def test_backwards_or_empty_is_refused(self):
        for start, end in (("11:00", "10:00"), ("10:00", "10:00")):
            with self.assertRaises(ValueError):
                slot(start, end)

    def test_overlap_matches_minute_by_minute_counting(self):
        hours = [(a, b) for a, b in itertools.product(range(7), repeat=2) if a < b]
        for (a, b), (c, d) in itertools.product(hours, repeat=2):
            one, two = (slot(f"{9 + s}:00", f"{9 + e}:00") for s, e in ((a, b), (c, d)))
            shared = set(range(a, b)) & set(range(c, d))
            self.assertEqual(one.overlaps(two), bool(shared))
            self.assertEqual(one.overlaps(two), two.overlaps(one))

    def test_touching_is_not_overlapping(self):
        self.assertFalse(slot("10:00", "11:00").overlaps(slot("11:00", "12:00")))


class Booking(unittest.TestCase):
    def test_all_shapes_of_overlap_are_refused(self):
        for start, end in (("9:00", "12:00"), ("10:15", "10:45"),
                           ("9:30", "10:30"), ("10:30", "11:30"),
                           ("10:00", "11:00")):
            one = depot.Depot(["V1"], travel=NONE)
            one.book(slot("10:00", "11:00"))
            with self.subTest(start=start), self.assertRaises(NoVan):
                one.book(slot(start, end))

    def test_second_van_and_cancel(self):
        one = depot.Depot(["V1", "V2"])
        ten = slot("10:00", "11:00")
        self.assertEqual([one.book(ten), one.book(ten)], ["V1", "V2"])
        with self.assertRaises(NoVan):
            one.book(ten)
        one.cancel("V1", ten)
        self.assertEqual(one.book(ten), "V1")

    def test_hours(self):
        one = depot.Depot(["V1"])
        for start, end in (("8:59", "10:00"), ("17:00", "18:01")):
            with self.assertRaises(Closed):
                one.book(slot(start, end))

    def test_never_too_close_and_never_refused_for_nothing(self):
        rng = random.Random(44)
        gap = timedelta(minutes=30)
        for _ in range(200):
            one = depot.Depot(["V1"])
            for _ in range(15):
                start = at("9:00") + timedelta(minutes=15 * rng.randint(0, 30))
                new = TimeSlot(start, start + timedelta(minutes=rng.choice((30, 60))))
                far = all(new.end + gap <= b.start or b.end + gap <= new.start
                          for b in one.booked("V1"))
                try:
                    one.book(new)
                    self.assertTrue(far)
                except NoVan:
                    self.assertFalse(far)


class BugHunt(unittest.TestCase):
    def test_first_slot_of_the_day(self):
        with self.assertRaises(Closed):
            step6_depot.Depot(["V1"]).book(slot("9:00", "10:00"))
        self.assertEqual(depot.Depot(["V1"]).book(slot("9:00", "10:00")), "V1")

    def test_travel_time_was_counted_twice(self):
        for module, free in ((step6_depot, False), (depot, True)):
            one = module.Depot(["V1"])
            one.book(slot("12:00", "13:00"))
            if free:
                one.book(slot("13:30", "14:30"))
            else:
                with self.assertRaises(NoVan):
                    one.book(slot("13:30", "14:30"))


class Exercise(unittest.TestCase):
    def test_free_time(self):
        one, day = depot.Depot(["V1"]), slot("9:00", "18:00")
        self.assertEqual(free_time(one, "V1", day), [day])
        one.book(slot("14:00", "15:00"))
        one.book(slot("9:00", "10:00"))
        self.assertEqual(
            free_time(one, "V1", day), [slot("10:00", "14:00"), slot("15:00", "18:00")])

    def test_other_days_are_left_out(self):
        one, day = depot.Depot(["V1"]), slot("9:00", "18:00")
        for days in (-1, 1):
            other = timedelta(days=days)
            one.book(TimeSlot(at("10:00") + other, at("11:00") + other))
        self.assertEqual(free_time(one, "V1", day), [day])


if __name__ == "__main__":
    unittest.main()
