"""The value that disappears, then the eviction nobody needed."""

import step6_cache
from cache import Cache
from policies import LeastRecent
from step4_simple import LruCache
from step5_skip_big import SkipBigCache, show_page

if __name__ == "__main__":
    big = "x" * 5000
    print("Parent:", len(show_page(LruCache(100), "sofa", big)), "letters")
    print("Child: ", show_page(SkipBigCache(100), "sofa", big))
    for module in (step6_cache.Cache, Cache):
        cache = module(2, LeastRecent())
        cache.set("mouse", "old price")
        cache.set("lamp", "page 2")
        cache.set("lamp", "page 2, new price")  # nothing new came in
        print("Mouse:", cache.get("mouse"))
