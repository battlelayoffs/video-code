"""Run: python -m unittest   (from this folder, nothing to install)"""

import random
import unittest

import step6_splits
from exercise_solution import ByNights
from group import Expense, Group
from samples import BILLS, trip
from splits import Equal, Exact, Percent, SplitError
from step4_simple import balances
from step5_children import EqualExpense, PercentExpense

ABC = ["A", "B", "C"]


def even_after(group):
    balance = group.balances()
    for p in group.settle():
        balance[p.payer] += p.amount
        balance[p.to] -= p.amount
    return not any(balance.values())


class Hook(unittest.TestCase):
    def test_nine_bills_three_payments(self):
        self.assertEqual(len(BILLS), 9)
        self.assertLessEqual(len(trip().settle()), 3)
        self.assertTrue(even_after(trip()))

    def test_never_more_than_one_less_than_the_people(self):
        rng = random.Random(46)
        for _ in range(300):
            people = [f"P{n}" for n in range(rng.randint(2, 7))]
            group = Group()
            for _ in range(rng.randint(1, 12)):
                some = tuple(rng.sample(people, rng.randint(1, len(people))))
                group.add(Expense("x", rng.choice(people),
                                  rng.randint(1, 99999), some, Equal()))
            self.assertEqual(sum(group.balances().values()), 0)
            self.assertLessEqual(len(group.settle()), len(people) - 1)
            self.assertTrue(even_after(group))

    def test_it_is_not_always_the_fewest(self):
        group = Group()  # D pays E 4, and B and C pay A: three are enough
        for payer, person, amount in (("A", "B", 3), ("A", "C", 2), ("E", "D", 4)):
            group.add(Expense("x", payer, amount, (person,), Equal()))
        self.assertEqual(len(group.settle()), 4)


class Shares(unittest.TestCase):
    def test_the_lost_paisa(self):
        self.assertEqual(sum(step6_splits.Equal().shares(10_000, ABC).values()), 9_999)
        self.assertEqual(Equal().shares(10_000, ABC), {"A": 3334, "B": 3333, "C": 3333})

    def test_shares_always_add_up(self):
        rng = random.Random(9)
        for _ in range(3000):
            total = rng.randint(1, 100_000)
            one = rng.randint(0, 100)
            two = rng.randint(0, 100 - one)
            percent = dict(zip(ABC, (one, two, 100 - one - two)))
            nights = {p: rng.randint(1, 9) for p in ABC}
            for split in (Equal(), Percent(percent), ByNights(nights)):
                shares = split.shares(total, ABC)
                self.assertEqual(sum(shares.values()), total)
                self.assertGreaterEqual(min(shares.values()), 0)

    def test_bad_splits_are_refused(self):
        for bad in (
            lambda: Percent({"A": 50, "B": 30, "C": 19}).shares(100, ABC),
            lambda: Percent({"A": 100}).shares(100, ABC),
            lambda: Exact({"A": 1, "B": 1, "C": 1}).shares(100, ABC),
            lambda: Equal().shares(100, []),
            lambda: ByNights({"A": 0, "B": 0, "C": 0}).shares(100, ABC),
        ):
            with self.assertRaises(SplitError):
                bad()

    def test_a_bad_bill_never_gets_into_the_group(self):
        group = Group()
        with self.assertRaises(SplitError):
            group.add(Expense("x", "A", 100, ("A", "B"), Percent({"A": 1, "B": 1})))
        self.assertEqual(group.balances(), {})


class Earlier(unittest.TestCase):
    def test_simple_and_children(self):
        self.assertEqual(balances([("A", 120_000), ("B", 40_000)], list("ABCD")),
                         {"A": 80_000, "B": 0, "C": -40_000, "D": -40_000})
        self.assertEqual(EqualExpense("A", 900, ABC).shares(), dict.fromkeys(ABC, 300))
        half = PercentExpense("A", 900, ["A", "B"], {"A": 50, "B": 50})
        self.assertEqual(half.shares(), {"A": 450, "B": 450})


if __name__ == "__main__":
    unittest.main()
