"""The slow catalog, and a proxy that stands in front of it."""

from abc import ABC, abstractmethod

from cache import Cache


class Catalog(ABC):
    @abstractmethod
    def page(self, product: str) -> str: ...


class SlowCatalog(Catalog):
    def __init__(self, pages: dict[str, str]) -> None:
        self._pages = pages
        self.trips = 0

    def page(self, product: str) -> str:
        self.trips += 1  # in real life: a slow trip to a database
        return self._pages[product]


class CachedCatalog(Catalog):
    def __init__(self, real: Catalog, cache: Cache, biggest: int) -> None:
        self._real = real
        self._cache = cache
        self._biggest = biggest

    def page(self, product: str) -> str:
        page = self._cache.get(product)
        if page is None:
            page = self._real.page(product)
            if len(page) <= self._biggest:
                self._cache.set(product, page)
        return page
