"""Run: python -m unittest   (from this folder, nothing to install)"""

import itertools
import random
import unittest

import step6_change
from change import CoinTube, coin_chain
from exercise_solution import close_with_key, open_with_key
from machine import Machine
from states import HasCard, HasCoins, Ready
from step4_simple import SimpleMachine
from step5_changes import FlagMachine
from step6_main import build_machine

BOX = {5: 1, 2: 4}


def money(box):
    return sum(value * count for value, count in box.items())


class Hook(unittest.TestCase):
    def test_eight_from_one_five_and_four_twos(self):
        self.assertIsNone(coin_chain([5, 2], step6_change.CoinTube).give(8, BOX))
        self.assertEqual(coin_chain([5, 2]).give(8, BOX), [2, 2, 2, 2])

    def test_final_chain_finds_change_whenever_there_is_some(self):
        chain = coin_chain([10, 5, 2, 1])
        for a, b, c, d in itertools.product(range(3), range(3), range(5), range(2)):
            box = {10: a, 5: b, 2: c, 1: d}
            possible = {
                10 * w + 5 * x + 2 * y + z
                for w in range(a + 1) for x in range(b + 1)
                for y in range(c + 1) for z in range(d + 1)
            }
            for amount in range(1, 20):
                coins = chain.give(amount, box)
                self.assertEqual(coins is not None, amount in possible)
                if coins:
                    self.assertEqual(sum(coins), amount)
                    for value in box:
                        self.assertLessEqual(coins.count(value), box[value])


class Simple(unittest.TestCase):
    def test_buy_and_sold_out(self):
        machine = SimpleMachine({"chips": 12}, {"chips": 1})
        self.assertEqual(machine.choose("chips"), "Please add 12")
        machine.insert(20)
        self.assertEqual(machine.choose("chips"), "chips, change 8")
        self.assertEqual(machine.choose("chips"), "Sold out")

    def test_simple_version_promises_change_it_may_not_have(self):
        machine = SimpleMachine({"chips": 12}, {"chips": 1})
        machine.insert(20)
        self.assertIn("change 8", machine.choose("chips"))  # from what coins?

    def test_flags(self):
        machine = FlagMachine({"chips": 12})
        self.assertEqual(machine.tap(), "Card ready")
        self.assertEqual(machine.insert(10), "Coin back: 10")
        self.assertEqual(machine.choose("chips"), "chips, 12 from your card")


class States(unittest.TestCase):
    def test_coins(self):
        machine = build_machine()
        self.assertIsInstance(machine.state, Ready)
        machine.insert(20)
        self.assertIsInstance(machine.state, HasCoins)
        self.assertEqual(machine.tap(), "Take your coins first")
        self.assertEqual(machine.choose("chips"), "chips, change [2, 2, 2, 2]")
        self.assertIsInstance(machine.state, Ready)

    def test_card(self):
        machine = build_machine()
        machine.tap()
        self.assertIsInstance(machine.state, HasCard)
        self.assertEqual(machine.insert(10), "Coin back: 10")
        self.assertEqual(machine.choose("water"), "water, paid by card")
        machine.tap()
        self.assertEqual(machine.choose("water"), "Sold out")

    def test_refused_card_drops_nothing(self):
        machine = build_machine()
        machine.charge_card = lambda amount: False
        machine.tap()
        self.assertEqual(machine.choose("water"), "Card refused")
        self.assertTrue(machine.has("water"))

    def test_no_change_keeps_the_snack_and_gives_the_coins_back(self):
        machine = Machine({"chips": 12}, {"chips": 1}, {}, coin_chain([5, 2]),
                          lambda amount: True)
        machine.insert(20)
        self.assertIn("No change", machine.choose("chips"))
        self.assertTrue(machine.has("chips"))
        self.assertEqual(machine.cancel(), "Coins back: [20]")

    def test_money_is_never_lost_or_made(self):
        rng = random.Random(41)
        for _ in range(500):
            box = {5: rng.randint(0, 2), 2: rng.randint(0, 4), 10: 1}
            start = money(box)
            machine = Machine({"chips": 12}, {"chips": 99}, box,
                              coin_chain([10, 5, 2]), lambda amount: True)
            sold = 0
            for _ in range(12):
                button = rng.choice(("insert", "tap", "choose", "cancel"))
                if button == "insert":
                    machine.insert(rng.choice((2, 5, 10)))
                elif button == "choose":
                    sold += machine.choose("chips").startswith("chips, change")
                else:
                    getattr(machine, button)()
            machine.cancel()
            self.assertEqual(money(box), start + 12 * sold)
            self.assertGreaterEqual(min(box.values()), 0)


class Exercise(unittest.TestCase):
    def test_service_gives_money_back_first(self):
        machine = build_machine()
        machine.insert(10)
        self.assertEqual(open_with_key(machine), "Coins back: [10]")
        self.assertEqual(machine.choose("chips"), "Being refilled")
        close_with_key(machine)
        self.assertEqual(machine.insert(10), "Paid 10")


if __name__ == "__main__":
    unittest.main()
