"""Run: python -m unittest   (from this folder, nothing to install)"""

import random
import unittest

import step6_cache
from cache import Cache
from catalog import CachedCatalog, SlowCatalog
from exercise_solution import LeastOften
from policies import FirstIn, LeastRecent
from step4_simple import LruCache
from step5_skip_big import SkipBigCache, show_page

BIG = "x" * 5000


def filled(cache):
    cache.set("a", "1"); cache.set("b", "2")
    return cache


class Hook(unittest.TestCase):
    def test_child_breaks_the_promise(self):
        self.assertEqual(show_page(LruCache(100), "sofa", BIG), BIG)
        self.assertIsNone(show_page(SkipBigCache(100), "sofa", BIG))

    def test_child_is_fine_with_small_pages(self):
        self.assertEqual(show_page(SkipBigCache(100), "a", "x"), "x")

    def test_child_can_even_show_an_old_page(self):
        cache = SkipBigCache(100)
        cache.set("sofa", "old")
        self.assertEqual(show_page(cache, "sofa", BIG), "old")


class Policies(unittest.TestCase):
    def test_least_recent(self):
        for cache in (LruCache(2), Cache(2, LeastRecent())):
            filled(cache).get("a")
            cache.set("c", "3")
            self.assertEqual([cache.get(k) for k in "abc"], ["1", None, "3"])

    def test_first_in(self):
        cache = filled(Cache(2, FirstIn()))
        cache.get("a")
        cache.set("c", "3")
        self.assertEqual([cache.get(k) for k in "abc"], [None, "2", "3"])

    def test_no_room_is_refused(self):
        for make in (lambda: LruCache(0), lambda: Cache(0, FirstIn())):
            with self.assertRaises(ValueError):
                make()


class BugHunt(unittest.TestCase):
    def test_updating_a_key_must_not_throw_anyone_out(self):
        old = filled(step6_cache.Cache(2, LeastRecent()))
        old.set("b", "new")
        self.assertIsNone(old.get("a"))
        new = filled(Cache(2, LeastRecent()))
        new.set("b", "new")
        self.assertEqual((new.get("a"), new.get("b")), ("1", "new"))


class Promise(unittest.TestCase):
    def test_every_cache_keeps_the_promise(self):
        rng = random.Random(38)
        for make in (LruCache, lambda n: Cache(n, LeastRecent()),
                     lambda n: Cache(n, FirstIn()),
                     lambda n: Cache(n, LeastOften())):
            cache = make(5)
            for _ in range(3000):
                key, value = str(rng.randint(1, 12)), str(rng.random())
                if rng.random() < 0.5:
                    cache.get(key)
                cache.set(key, value)
                self.assertEqual(cache.get(key), value)
                self.assertLessEqual(len(cache._data), 5)

    def test_simple_and_final_agree(self):
        rng = random.Random(6)
        one, two = LruCache(4), Cache(4, LeastRecent())
        for _ in range(3000):
            key = str(rng.randint(1, 9))
            if rng.random() < 0.5:
                self.assertEqual(one.get(key), two.get(key))
            else:
                value = str(rng.random())
                one.set(key, value); two.set(key, value)


class Proxy(unittest.TestCase):
    def test_fewer_trips_and_the_same_pages(self):
        pages = {"mouse": "page 1", "sofa": BIG}
        slow = SlowCatalog(pages)
        shop = CachedCatalog(slow, Cache(2, LeastRecent()), biggest=1000)
        for product in ("mouse", "mouse", "mouse", "sofa", "sofa"):
            self.assertEqual(shop.page(product), pages[product])
        self.assertEqual(slow.trips, 3)

    def test_a_page_that_grew_stays_old_until_it_is_thrown_out(self):
        pages = {"sofa": "small", "mouse": "page 1", "lamp": "page 2"}
        shop = CachedCatalog(SlowCatalog(pages), Cache(2, LeastRecent()), 1000)
        shop.page("sofa")
        pages["sofa"] = BIG
        self.assertEqual(shop.page("sofa"), "small")
        shop.page("mouse"); shop.page("lamp")  # the sofa has to leave
        self.assertEqual(shop.page("sofa"), BIG)


class Exercise(unittest.TestCase):
    def test_least_often(self):
        cache = filled(Cache(2, LeastOften()))
        cache.get("a"); cache.get("a"); cache.get("b")
        cache.set("c", "3")
        self.assertEqual([cache.get(k) for k in "abc"], ["1", None, "3"])

    def test_a_tie_goes_to_the_one_that_came_first(self):
        cache = filled(Cache(2, LeastOften()))
        cache.get("b"); cache.get("a")  # equal, and "a" was used last
        cache.set("c", "3")
        self.assertIsNone(cache.get("a"))


if __name__ == "__main__":
    unittest.main()
