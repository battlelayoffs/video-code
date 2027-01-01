"""Run: python -m unittest   (from this folder, nothing to install)"""

import threading
import unittest

import desk
import step5_screens
import step6_desk
from exercise_solution import seats_together
from fakes import Bank, FakeClock, Refused
from show import SeatTaken, Show
from step4_simple import SimpleShow

SEATS = {"F6": "normal", "F7": "normal", "F8": "normal", "A1": "vip"}
PRICES = {"normal": 250, "vip": 500}


def setup(module=desk, bank=None):
    clock, bank = FakeClock(), bank or Bank()
    show = Show(SEATS, clock)
    return clock, bank, show, module.BookingDesk(show, PRICES, bank)


class Hook(unittest.TestCase):
    def late(self, module):
        clock, bank, show, one = setup(module)
        one.choose(["F7"], "C1")
        clock.skip(minutes=10)
        one.choose(["F7"], "C2")
        clock.skip(seconds=4)
        with self.assertRaises(SeatTaken):
            one.pay(["F7"], "C1")
        return bank.taken.get("C1", 0), show.owner("F7")

    def test_paid_for_someone_elses_seat(self):
        self.assertEqual(self.late(step6_desk), (250, "C2"))

    def test_final_never_takes_the_money(self):
        self.assertEqual(self.late(desk), (0, "C2"))


class Simple(unittest.TestCase):
    def test_two_people_pay_for_one_seat(self):
        show, paid = SimpleShow(["F7"]), []

        def c1_pays():
            show.buy("F7", "C2", pay=lambda: paid.append("C2"))
            paid.append("C1")

        show.buy("F7", "C1", pay=c1_pays)
        self.assertEqual(paid, ["C2", "C1"])


class Holds(unittest.TestCase):
    def test_all_seats_or_none(self):
        _, _, show, one = setup()
        one.choose(["F7"], "C1")
        with self.assertRaises(SeatTaken):
            one.choose(["F6", "F7"], "C2")
        self.assertIsNone(show.owner("F6"))

    def test_hold_ends_at_ten_minutes(self):
        clock, _, show, one = setup()
        one.choose(["F7"], "C1")
        clock.skip(minutes=9, seconds=59)
        self.assertEqual(show.owner("F7"), "C1")
        clock.skip(seconds=1)
        self.assertIsNone(show.owner("F7"))

    def test_late_but_nobody_took_it(self):
        clock, bank, show, one = setup()
        one.choose(["F7"], "C1")
        clock.skip(minutes=30)
        one.pay(["F7"], "C1")
        self.assertEqual((bank.taken["C1"], show.owner("F7")), (250, "C1"))

    def test_sold_is_sold_even_to_the_same_person(self):
        _, bank, _, one = setup()
        one.choose(["F7"], "C1")
        one.pay(["F7"], "C1")
        with self.assertRaises(SeatTaken):
            one.pay(["F7"], "C1")  # pressed the button twice
        self.assertEqual(bank.taken["C1"], 250)

    def test_fifty_people_one_seat(self):
        _, _, show, one = setup()
        start, got = threading.Barrier(50), []

        def try_it(name):
            start.wait()
            try:
                one.choose(["F7", "F8"], name)
                got.append(name)
            except SeatTaken:
                pass

        threads = [threading.Thread(target=try_it, args=(f"C{n}",)) for n in range(50)]
        for t in threads: t.start()
        for t in threads: t.join()
        self.assertEqual(len(got), 1)
        self.assertEqual({show.owner("F7"), show.owner("F8")}, set(got))


class Money(unittest.TestCase):
    def test_prices(self):
        _, _, _, one = setup()
        self.assertEqual(one.choose(["F7", "A1"], "C1"), 750)

    def test_the_counter_forgot_vip(self):
        for screen, paid in ((step5_screens.website, 500),
                             (step5_screens.phone_app, 500),
                             (step5_screens.ticket_counter, 250)):
            _, bank, show, _ = setup()
            screen(show, bank, ["A1"], "C1")
            self.assertEqual(bank.taken["C1"], paid)

    def test_slow_bank_means_a_refund(self):
        clock, bank, show, one = setup()
        one.choose(["F7"], "C1")
        charge = bank.charge

        def slow(customer, amount):
            clock.skip(minutes=11)
            show.hold(["F7"], "C2")
            charge(customer, amount)

        bank.charge = slow
        with self.assertRaises(SeatTaken):
            one.pay(["F7"], "C1")
        self.assertEqual((bank.taken["C1"], show.owner("F7")), (0, "C2"))

    def test_refused_card_sells_nothing(self):
        _, bank, show, one = setup()
        one.choose(["F7"], "C1")

        def refuse(customer, amount):
            raise Refused

        bank.charge = refuse
        with self.assertRaises(Refused):
            one.pay(["F7"], "C1")
        self.assertNotIn("F7", show._sold)


class Exercise(unittest.TestCase):
    def test_together(self):
        _, _, show, one = setup()
        row = ["F6", "F7", "F8"]
        self.assertEqual(seats_together(show, row, 2), ["F6", "F7"])
        one.choose(["F7"], "C1")
        self.assertEqual(seats_together(show, row, 2), [])
        self.assertEqual(seats_together(show, row, 1), ["F6"])


if __name__ == "__main__":
    unittest.main()
