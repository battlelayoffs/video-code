"""Run: python -m unittest   (from this folder, nothing to install)"""

import os
import random
import tempfile
import unittest

import step5_changes
from exercise_solution import WithProgress
from memory import many_lines, peak
from samples import MONDAY, TUESDAY
from step4_simple import loyal_customers
from steps import count, loyal, parse, read_visits, top_customers, without_bots
from visit_log import VisitLog, Without, lines_of

BOTH = MONDAY + TUESDAY


def is_bot(visit):
    return visit.customer.startswith("bot")


class Hook(unittest.TestCase):
    def test_the_second_walk_finds_nothing(self):
        visits = read_visits(BOTH)
        self.assertEqual(count(visits), 10)
        self.assertEqual(loyal(visits), [])

    def test_visit_log_can_be_walked_twice(self):
        visits = VisitLog(lambda: BOTH)
        self.assertEqual(count(visits), 10)
        self.assertEqual(loyal(visits), ["C1", "C2", "bot-7"])
        self.assertEqual(count(visits), 10)
        self.assertEqual(visits.bad_lines, 1)

    def test_filter_can_be_walked_twice(self):
        people = Without(VisitLog(lambda: BOTH), is_bot)
        for _ in range(2):
            self.assertEqual(loyal(people), ["C1", "C2"])


class Rules(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(loyal_customers(BOTH), ["C1", "C2", "bot-7"])
        self.assertEqual(step5_changes.loyal_customers(BOTH, True), ["C1", "C2"])

    def test_same_page_twice_counts_once(self):
        lines = ["2027-01-11T09,C,home", "2027-01-12T09,C,home"]
        self.assertEqual(loyal(read_visits(lines)), [])

    def test_bad_lines(self):
        for line in ("", "a,b", "a,b,c,d", "a,,c"):
            self.assertIsNone(parse(line))

    def test_top(self):
        people = Without(VisitLog(lambda: BOTH), is_bot)
        self.assertEqual(top_customers(people, 2), ["C1", "C2"])

    def test_all_versions_agree(self):
        rng = random.Random(43)
        for _ in range(200):
            lines = [
                f"2027-01-1{rng.randint(1, 3)}T09:00,"
                f"{rng.choice(['A', 'B', 'C', 'bot-1'])},{rng.choice('xyz')}"
                for _ in range(rng.randint(0, 12))
            ]
            self.assertEqual(loyal(read_visits(lines)), loyal_customers(lines))
            people = Without(VisitLog(lambda: lines), is_bot)
            self.assertEqual(loyal(people),
                             step5_changes.loyal_customers(lines, True))
            self.assertEqual(loyal(people), loyal(without_bots(read_visits(lines))))


class Files(unittest.TestCase):
    def test_real_files(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = []
            for name, lines in (("mon", MONDAY), ("tue", TUESDAY)):
                paths.append(os.path.join(folder, name))
                with open(paths[-1], "w", encoding="utf-8") as file:
                    file.write("\n".join(lines))
            visits = VisitLog(lambda: lines_of(paths))
            self.assertEqual(count(visits), 10)
            self.assertEqual(loyal(visits), ["C1", "C2", "bot-7"])

    def test_one_by_one_needs_far_less_memory(self):
        whole = peak(lambda: count(list(read_visits(many_lines(20_000)))))
        single = peak(lambda: count(read_visits(many_lines(20_000))))
        self.assertGreater(whole, 100 * single)


class Exercise(unittest.TestCase):
    def test_progress(self):
        said = []
        visits = WithProgress(VisitLog(lambda: BOTH), 4, said.append)
        self.assertEqual(loyal(visits), ["C1", "C2", "bot-7"])
        self.assertEqual(said, ["4 visits so far", "8 visits so far"])


if __name__ == "__main__":
    unittest.main()
