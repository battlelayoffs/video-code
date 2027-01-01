"""Run: python -m unittest   (from this folder, nothing to install)"""

import random
import unittest

import history
import step6_history
from actions import Add, AllOrNothing, Take
from exercise_solution import SetCount
from step4_simple import NotEnough, Stock, pack_order
from step5_copies import CopyHistory
from step6_main import move, order


def stocked(**counts):
    stock = Stock()
    for item, n in counts.items():
        stock.add(item, n)
    return stock


class Hook(unittest.TestCase):
    def test_a_failed_order_loses_two_keyboards(self):
        stock = stocked(keyboard=2)
        with self.assertRaises(NotEnough):
            pack_order(stock, {"keyboard": 2, "mouse": 1})
        self.assertEqual(stock.count("keyboard"), 0)

    def test_all_or_nothing_puts_them_back(self):
        stock = stocked(keyboard=2)
        with self.assertRaises(NotEnough):
            history.History().run(order(stock, {"keyboard": 2, "mouse": 1}))
        self.assertEqual(stock.count("keyboard"), 2)


class Copies(unittest.TestCase):
    def test_undo_wipes_out_someone_elses_work(self):
        stock = stocked(keyboard=10)
        copies = CopyHistory(stock)
        copies.before_action()
        stock.take("keyboard", 1)  # me
        stock.add("mouse", 5)  # a colleague, at the other end
        copies.undo()
        self.assertEqual(stock.count("mouse"), 0)

    def test_actions_leave_it_alone(self):
        stock, past = stocked(keyboard=10), history.History()
        past.run(Take(stock, "keyboard", 1))
        stock.add("mouse", 5)
        past.undo()
        self.assertEqual((stock.count("keyboard"), stock.count("mouse")), (10, 5))


class Undo(unittest.TestCase):
    def test_undo_redo_and_the_ends(self):
        stock, past = Stock(), history.History()
        self.assertFalse(past.undo())
        past.run(Add(stock, "keyboard", 3))
        self.assertTrue(past.undo())
        self.assertEqual(stock.count("keyboard"), 0)
        self.assertTrue(past.redo())
        self.assertFalse(past.redo())
        self.assertEqual(stock.count("keyboard"), 3)

    def test_a_new_action_ends_the_old_future(self):
        for module, expected in ((step6_history, 6), (history, 9)):
            stock, past = Stock(), module.History()
            past.run(Add(stock, "keyboard", 10))
            past.run(Take(stock, "keyboard", 3))
            past.undo()
            past.run(Take(stock, "keyboard", 1))
            past.redo()
            self.assertEqual(stock.count("keyboard"), expected)

    def test_a_failed_undo_is_not_forgotten(self):
        stock, past = Stock(), history.History()
        past.run(Add(stock, "keyboard", 3))
        stock.take("keyboard", 3)  # somebody already sold them
        with self.assertRaises(NotEnough):
            past.undo()
        stock.add("keyboard", 3)
        self.assertTrue(past.undo())

    def test_only_the_last_few_are_kept(self):
        stock, past = Stock(), history.History(most=2)
        for _ in range(3):
            past.run(Add(stock, "keyboard", 1))
        self.assertEqual([past.undo() for _ in range(3)], [True, True, False])
        self.assertEqual(stock.count("keyboard"), 1)

    def test_a_move_goes_back_both_ways(self):
        pune, delhi, past = stocked(keyboard=5), Stock(), history.History()
        past.run(move(pune, delhi, "keyboard", 5))
        self.assertEqual((pune.count("keyboard"), delhi.count("keyboard")), (0, 5))
        past.undo()
        self.assertEqual((pune.count("keyboard"), delhi.count("keyboard")), (5, 0))

    def test_undo_is_all_or_nothing_too(self):
        stock, past = Stock(), history.History()
        past.run(AllOrNothing([Add(stock, "a", 1), Add(stock, "b", 1)]))
        stock.take("a", 1)  # somebody already sold it
        with self.assertRaises(NotEnough):
            past.undo()
        self.assertEqual((stock.count("a"), stock.count("b")), (0, 1))

    def test_reverse_order_matters(self):
        stock = Stock()
        both = AllOrNothing([Add(stock, "keyboard", 3), Take(stock, "keyboard", 3)])
        both.do()
        both.undo()  # forwards would try to take 3 from an empty shelf
        self.assertEqual(stock.count("keyboard"), 0)

    def test_undo_everything_always_gets_back_to_the_start(self):
        rng = random.Random(42)
        for _ in range(300):
            stock, past = stocked(a=5, b=5, c=5), history.History()
            start = dict(stock._counts)
            for _ in range(20):
                item, n = rng.choice("abc"), rng.randint(1, 4)
                action = rng.choice((
                    Add(stock, item, n), Take(stock, item, n),
                    order(stock, {"a": n, "b": 1, "c": n}),
                    SetCount(stock, item, n),
                ))
                before = dict(stock._counts)
                try:
                    past.run(action)
                except NotEnough:
                    self.assertEqual(stock._counts, before)
            while past.undo():
                pass
            self.assertEqual(stock._counts, start)


class Exercise(unittest.TestCase):
    def test_stock_count(self):
        stock, past = stocked(keyboard=10), history.History()
        past.run(SetCount(stock, "keyboard", 7))
        self.assertEqual(stock.count("keyboard"), 7)
        past.undo()
        self.assertEqual(stock.count("keyboard"), 10)


if __name__ == "__main__":
    unittest.main()
