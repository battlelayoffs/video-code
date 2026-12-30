"""The perfect child class. It is a cache, and it changes one method."""

from step4_simple import LruCache


class SkipBigCache(LruCache):
    def set(self, key: str, value: str) -> None:
        if len(value) > 1000:
            return  # too big, so don't keep it
        super().set(key, value)


def show_page(cache: LruCache, key: str, page: str) -> str | None:
    cache.set(key, page)
    return cache.get(key)
