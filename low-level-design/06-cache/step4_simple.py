"""The simple version: keep the newest used keys, drop the oldest used."""

from collections import OrderedDict


class LruCache:
    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("A cache needs room for at least one key")
        self._capacity = capacity
        self._data: OrderedDict[str, str] = OrderedDict()  # oldest use first

    def get(self, key: str) -> str | None:
        if key not in self._data:
            return None
        value = self._data.pop(key)
        self._data[key] = value  # back in at the end: just used
        return value

    def set(self, key: str, value: str) -> None:
        if key in self._data:
            self._data.pop(key)
        elif len(self._data) == self._capacity:
            oldest = next(iter(self._data))
            del self._data[oldest]
        self._data[key] = value
