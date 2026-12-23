"""Run: python -m unittest -v   (from this folder)"""

import difflib
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timedelta
from io import StringIO
from pathlib import Path

import main as final_main
import parking_lot as final
import step4_main
import step4_simple as simple
import step5_electric as electric
from exercise_solution import FreeFirstMinutes
from step3_open_counter import OpenLot, entry_gate, exit_gate
from step6_if_else import fee_for
from step7_unpaid_bug import UnpaidLot

RATES = {"BIKE": 10, "CAR": 20, "TRUCK": 50, "ELECTRIC_CAR": 25}
SPOTS = [("F1-R1", 1, "REGULAR"), ("F0-S1", 0, "SMALL"), ("F0-R1", 0, "REGULAR"), ("F1-L1", 1, "LARGE")]


class FakeClock:
    def __init__(self) -> None:
        self.now = datetime(2026, 12, 23, 9, 0)

    def __call__(self) -> datetime:
        return self.now


def hourly(m=final):
    return m.HourlyPricing({m.VehicleType[name]: rate for name, rate in RATES.items()})


class SharedRules:
    """The same behaviour must hold before and after the redesign."""

    def setUp(self):
        self.clock = FakeClock()
        spots = [self.m.Spot(i, f, self.m.SpotType[t]) for i, f, t in SPOTS]
        self.lot = self.make(spots)
        self.V = self.m.VehicleType

    def test_two_and_a_half_hours_costs_three(self):
        ticket = self.lot.park("A", self.V.CAR)
        self.clock.now += timedelta(hours=2, minutes=30)
        self.assertEqual(self.lot.leave(ticket.ticket_id), 60)

    def test_exact_hour(self):
        b = self.lot.park("B", self.V.CAR)
        self.clock.now += timedelta(hours=2)
        self.assertEqual(self.lot.leave(b.ticket_id), 40)

    def test_lowest_floor_then_bigger_spot_then_full(self):
        ids = [self.lot.park(p, self.V.CAR).spot.spot_id for p in "ABC"]
        self.assertEqual(ids, ["F0-R1", "F1-R1", "F1-L1"])
        with self.assertRaises(self.m.LotFullError):
            self.lot.park("D", self.V.CAR)

    def test_freed_spot_is_reused_lowest_first(self):
        a = self.lot.park("A", self.V.CAR)
        self.lot.park("B", self.V.CAR)
        self.lot.leave(a.ticket_id)
        self.assertEqual(self.lot.park("C", self.V.CAR).spot.spot_id, "F0-R1")

    def test_leaving_at_once_costs_one_hour(self):
        ticket = self.lot.park("A", self.V.CAR)
        self.assertEqual(self.lot.leave(ticket.ticket_id), 20)

    def test_floor_2_comes_before_floor_10(self):
        spots = [self.m.Spot(f"F{f}-R1", f, self.m.SpotType.REGULAR) for f in (10, 2)]
        lot = self.make(spots)
        first = lot.park("A", self.V.CAR)
        self.assertEqual(first.spot.floor, 2)
        lot.park("B", self.V.CAR)
        lot.leave(first.ticket_id)
        self.assertEqual(lot.park("C", self.V.CAR).spot.floor, 2)

    def test_same_plate_twice_and_ticket_twice(self):
        a = self.lot.park("A", self.V.BIKE)
        with self.assertRaises(self.m.AlreadyParkedError):
            self.lot.park("A", self.V.BIKE)
        self.lot.leave(a.ticket_id)
        with self.assertRaises(self.m.UnknownTicketError):
            self.lot.leave(a.ticket_id)


class TestSimple(SharedRules, unittest.TestCase):
    m = simple

    def make(self, spots):
        return simple.ParkingLot(spots, self.clock)


class TestFinal(SharedRules, unittest.TestCase):
    m = final

    def make(self, spots):
        return final.ParkingLot(spots, hourly(), self.clock)

    def test_electric_car_prefers_charging(self):
        spots = [final.Spot(i, f, final.SpotType[t]) for i, f, t in SPOTS + [("F2-C1", 2, "CHARGING")]]
        lot = final.ParkingLot(spots, hourly(), self.clock)
        self.assertEqual(lot.park("E1", self.V.ELECTRIC_CAR).spot.spot_id, "F2-C1")
        self.assertEqual(lot.park("E2", self.V.ELECTRIC_CAR).spot.spot_id, "F0-R1")

    def test_unpaid_bug_loses_the_car(self):
        class Broken(final.PricingStrategy):
            def fee(self, ticket, left_at):
                raise RuntimeError("price service down")

        lot = UnpaidLot([final.Spot("F0-R1", 0, final.SpotType.REGULAR)], Broken(), self.clock)
        ticket = lot.park("A", self.V.CAR)
        with self.assertRaises(RuntimeError):
            lot.leave(ticket.ticket_id)
        with self.assertRaises(final.UnknownTicketError):  # ticket gone, nothing paid
            lot.leave(ticket.ticket_id)
        lot.park("B", self.V.CAR)  # and the spot has been given away

    def test_failed_fee_leaves_the_car_parked(self):
        class Broken(final.PricingStrategy):
            def fee(self, ticket, left_at):
                raise RuntimeError("price service down")

        lot = final.ParkingLot([final.Spot("F0-R1", 0, final.SpotType.REGULAR)], Broken(), self.clock)
        ticket = lot.park("A", self.V.CAR)
        with self.assertRaises(RuntimeError):
            lot.leave(ticket.ticket_id)
        with self.assertRaises(final.AlreadyParkedError):
            lot.park("A", self.V.CAR)

    def test_interface_cannot_be_created(self):
        with self.assertRaises(TypeError):
            final.PricingStrategy()


class TestSteps(unittest.TestCase):
    def test_open_counter_ends_up_wrong(self):
        lot = OpenLot(free=1)
        with redirect_stdout(StringIO()):
            entry_gate(lot)
            exit_gate(lot)
        self.assertEqual(lot.free, 0)  # the lot is empty, and says it is full

    def test_electric_cars_only_add_four_lines(self):
        here = Path(__file__).parent
        old, new = ((here / f).read_text(encoding="utf-8").splitlines()[1:] for f in ("step4_simple.py", "step5_electric.py"))
        changes = [line for line in difflib.ndiff(old, new) if line[0] in "+-"]
        self.assertEqual([line[0] for line in changes], ["+"] * 4)

    def test_electric_car_at_step_5(self):
        clock = FakeClock()
        spots = [electric.Spot("C", 2, electric.SpotType.CHARGING), electric.Spot("R", 0, electric.SpotType.REGULAR)]
        lot = electric.ParkingLot(spots, clock)
        ticket = lot.park("E", electric.VehicleType.ELECTRIC_CAR)
        self.assertEqual(ticket.spot.spot_id, "C")
        self.assertEqual(lot.leave(ticket.ticket_id), 25)

    def test_exercise(self):
        clock = FakeClock()
        spots = [final.Spot("R", 0, final.SpotType.REGULAR)]
        for inner, later in ((hourly(), 20), (final.DailyPricing(300), 300), (final.FlatPricing(150), 150)):
            lot = final.ParkingLot(spots, FreeFirstMinutes(inner, timedelta(minutes=15)), clock)
            quick = lot.park("A", final.VehicleType.CAR)
            clock.now += timedelta(minutes=15)
            self.assertEqual(lot.leave(quick.ticket_id), 0)
            slow = lot.park("A", final.VehicleType.CAR)
            clock.now += timedelta(minutes=16)
            self.assertEqual(lot.leave(slow.ticket_id), later)


class TestSites(unittest.TestCase):
    def test_if_else_and_strategy_agree(self):
        clock = FakeClock()
        strategies = {"mall": hourly(), "airport": final.DailyPricing(300), "stadium": final.FlatPricing(150)}
        expected_26h = {"mall": 520, "airport": 600, "stadium": 150}
        old = simple.ParkingLot([simple.Spot("R", 0, simple.SpotType.REGULAR)], clock).park("A", simple.VehicleType.CAR)
        new = final.ParkingLot([final.Spot("R", 0, final.SpotType.REGULAR)], hourly(), clock).park("A", final.VehicleType.CAR)
        for site, strategy in strategies.items():
            left_at = clock.now + timedelta(hours=26)
            self.assertEqual(fee_for(site, old, left_at), expected_26h[site])
            self.assertEqual(strategy.fee(new, left_at), expected_26h[site])


class TestPrograms(unittest.TestCase):
    def output(self, program):
        with redirect_stdout(StringIO()) as out:
            program.main()
        return out.getvalue().splitlines()

    def test_step_4_program(self):
        self.assertEqual(self.output(step4_main), ["8 spots", "ticket 1 spot F0-R1", "fee 60"])

    def test_final_program(self):
        self.assertEqual(self.output(final_main), ["[520, 600, 150]"])


if __name__ == "__main__":
    unittest.main()
