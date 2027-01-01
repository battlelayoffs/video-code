"""Run: python -m unittest   (from this folder, nothing to install)"""

import random
import unittest

import step6_main
from all_at_once import all_at_once
from exercise_solution import SiteLimiter
from fake_clock import FakeClock
from rate_limiter import RateLimiter, TieredLimiter
from step4_simple import SimpleLimiter
from step5_race import RacyLimiter
from step6_lock import LockedLimiter
from step6_singleton import TheLimiter


class Hook(unittest.TestCase):
    def test_one_by_one_ten_get_in(self):
        limiter = RacyLimiter(10)
        self.assertEqual(sum(limiter.allow("U1") for _ in range(20)), 10)

    def test_together_all_fifty_get_in(self):
        self.assertEqual(all_at_once(RacyLimiter(10).allow), 50)

    def test_a_lock_lets_exactly_ten_in(self):
        for kind in (LockedLimiter, RateLimiter):
            for _ in range(20):
                self.assertEqual(all_at_once(kind(10, 1e9).allow), 10)


class Windows(unittest.TestCase):
    def test_limit_and_new_minute(self):
        for kind in (SimpleLimiter, LockedLimiter, RateLimiter):
            clock = FakeClock()
            limiter = kind(3, clock=clock)
            self.assertEqual([limiter.allow("U1") for _ in range(4)],
                             [True, True, True, False])
            self.assertTrue(limiter.allow("U2"))
            clock.now = 59.9
            self.assertFalse(limiter.allow("U1"))
            clock.now = 60
            self.assertTrue(limiter.allow("U1"))

    def test_double_burst_at_the_edge(self):
        clock = FakeClock()
        limiter = RateLimiter(10, clock=clock)
        clock.now = 59.9
        first = sum(limiter.allow("U1") for _ in range(10))
        clock.now = 60.1
        self.assertEqual(first + sum(limiter.allow("U1") for _ in range(10)), 20)

    def test_all_versions_agree(self):
        rng, clock = random.Random(39), FakeClock()
        limiters = [k(3, clock=clock) for k in
                    (SimpleLimiter, LockedLimiter, RateLimiter)]
        for _ in range(3000):
            clock.now += rng.random() * 10
            user = f"U{rng.randint(1, 4)}"
            self.assertEqual(len({one.allow(user) for one in limiters}), 1)


class Memory(unittest.TestCase):
    def test_old_users_are_forgotten(self):
        sizes = []
        for kind in (LockedLimiter, RateLimiter):
            clock = FakeClock()
            limiter = kind(10, clock=clock)
            for n in range(6000):
                clock.now = n
                limiter.allow(f"U{n}")
            sizes.append(len(limiter._counts))
        self.assertEqual(sizes, [6000, 60])


class Singleton(unittest.TestCase):
    def setUp(self):
        TheLimiter._only = None
        self.addCleanup(setattr, TheLimiter, "_only", None)

    def test_second_limit_is_silently_ignored(self):
        first, second = TheLimiter.get(10), TheLimiter.get(100)
        self.assertIs(first, second)
        self.assertEqual(sum(second.allow("U1") for _ in range(100)), 10)

    def test_two_separate_limiters_let_twice_as_many_in(self):
        website, phone = RateLimiter(10), RateLimiter(10)
        total = sum(one.allow("U1") for one in (website, phone) for _ in range(20))
        self.assertEqual(total, 20)


class Tiers(unittest.TestCase):
    def test_free_and_premium(self):
        limiter = step6_main.build_limiter()
        self.assertEqual(sum(limiter.allow("U1") for _ in range(200)), 10)
        self.assertEqual(sum(limiter.allow("U7") for _ in range(200)), 100)

    def test_bad_limits_are_refused(self):
        for bad in ((0, 60), (1, 0)):
            with self.assertRaises(ValueError):
                RateLimiter(*bad)


class Exercise(unittest.TestCase):
    def test_site_limit_on_top(self):
        site = SiteLimiter(RateLimiter(10, 1e9), RateLimiter(15, 1e9))
        self.assertEqual(sum(site.allow("U1") for _ in range(20)), 10)
        self.assertEqual(sum(site.allow("U2") for _ in range(20)), 5)


if __name__ == "__main__":
    unittest.main()
