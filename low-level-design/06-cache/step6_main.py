from cache import Cache
from catalog import CachedCatalog, SlowCatalog
from policies import FirstIn, LeastRecent

PAGES = {"mouse": "page 1", "lamp": "page 2", "sofa": "x" * 5000}

if __name__ == "__main__":
    for policy in (LeastRecent(), FirstIn()):
        cache = Cache(2, policy)
        cache.set("mouse", "page 1")
        cache.set("lamp", "page 2")
        cache.get("mouse")
        cache.set("desk", "page 3")
        print(type(policy).__name__, "kept mouse:", cache.get("mouse"))

    slow = SlowCatalog(PAGES)
    shop = CachedCatalog(slow, Cache(2, LeastRecent()), biggest=1000)
    for product in ("mouse", "mouse", "mouse", "sofa", "sofa"):
        shop.page(product)
    print("5 pages shown,", slow.trips, "slow trips")
