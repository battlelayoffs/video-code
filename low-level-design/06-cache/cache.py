"""The final cache."""

from policies import EvictionPolicy


class Cache:
    """Promise: what you set, you can get back right after."""

    def __init__(self, capacity: int, policy: EvictionPolicy) -> None:
        if capacity < 1:
            raise ValueError("A cache needs room for at least one key")
        self._capacity = capacity
        self._policy = policy
        self._data: dict[str, str] = {}

    def get(self, key: str) -> str | None:
        if key not in self._data:
            return None
        self._policy.used(key)
        return self._data[key]

    def set(self, key: str, value: str) -> None:
        if key in self._data:
            self._policy.used(key)
        else:
            self._make_room()
            self._policy.added(key)
        self._data[key] = value

    def _make_room(self) -> None:
        if len(self._data) == self._capacity:
            leaving = self._policy.victim()
            del self._data[leaving]
            self._policy.removed(leaving)
