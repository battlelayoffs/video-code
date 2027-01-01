"""Run: python -m unittest   (from this folder, nothing to install)"""

import random
import unittest

from building import Building, NoLift
from choosers import Closest
from exercise_solution import LeastBusy
from lift import Lift
from main import steps_until_ten
from step4_simple import NearestLift


def run(lift):
    opened = []
    for _ in range(200):
        if lift.step():
            opened.append(lift.floor)
    return opened


class Hook(unittest.TestCase):
    def test_floor_ten_never_gets_a_lift(self):
        self.assertIsNone(steps_until_ten(NearestLift(1), 100_000))

    def test_one_direction_gets_there(self):
        self.assertLess(steps_until_ten(Lift(1)), 40)


class OneLift(unittest.TestCase):
    def test_order(self):
        for kind, start, stops, order in (
            (NearestLift, 5, {4, 7, 1}, [4, 1, 7]),
            (Lift, 5, {4, 7, 1, 9}, [7, 9, 4, 1]),
        ):
            lift = kind(start)
            lift.waiting |= stops
            self.assertEqual(run(lift), order)

    def test_every_stop_is_made_once(self):
        rng = random.Random(47)
        for _ in range(300):
            lift = Lift(rng.randint(0, 10))
            stops = {rng.randint(0, 10) for _ in range(6)}
            lift.waiting |= stops
            self.assertEqual(sorted(run(lift)), sorted(stops))

    def test_nothing_to_do(self):
        self.assertEqual(run(Lift(3)), [])

    def test_already_there(self):
        lift = Lift(3)
        lift.waiting.add(3)
        self.assertTrue(lift.step())
        self.assertEqual(lift.stops, set())


class Buildings(unittest.TestCase):
    def test_a_broken_lift_hands_its_callers_over(self):
        lifts = [Lift(0), Lift(9)]
        building = Building(lifts, Closest())
        self.assertIs(building.call(8), lifts[1])
        lifts[1].inside.add(2)
        building.take_out(lifts[1])
        self.assertEqual(lifts[0].waiting, {8})
        self.assertEqual(lifts[1].inside, {2})  # those people need a person

    def test_nobody_is_forgotten_when_all_lifts_are_out(self):
        lift = Lift(0)
        building = Building([lift], Closest())
        building.call(8)
        building.take_out(lift)
        with self.assertRaises(NoLift):
            building.call(3)
        building.bring_back(lift)
        self.assertEqual(lift.waiting, {3, 8})

    def test_everyone_is_served(self):
        rng = random.Random(7)
        for chooser in (Closest(), LeastBusy()):
            lifts = [Lift(0), Lift(5), Lift(10)]
            building = Building(lifts, chooser)
            for _ in range(500):
                if rng.random() < 0.3:
                    building.call(rng.randint(0, 10))
                building.step()
            for _ in range(100):
                building.step()
            self.assertFalse(any(lift.stops for lift in lifts))


class Exercise(unittest.TestCase):
    def test_least_busy(self):
        busy, calm = Lift(4), Lift(9)
        busy.waiting |= {1, 2}
        self.assertIs(LeastBusy().choose([busy, calm], 5), calm)


if __name__ == "__main__":
    unittest.main()
