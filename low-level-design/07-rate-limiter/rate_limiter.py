"""The final version: safe with many threads, and it forgets old users."""

import threading
import time
from collections.abc import Callable


class RateLimiter:
    def __init__(
        self, limit: int, window: float = 60,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if limit < 1 or window <= 0:
            raise ValueError("Limit and window must be above zero")
        self._limit = limit
        self._window = window
        self._clock = clock
        self._lock = threading.Lock()
        self._now = 0
        self._counts: dict[str, int] = {}

    def allow(self, user: str) -> bool:
        with self._lock:
            now = int(self._clock() // self._window)
            if now != self._now:
                self._now = now
                self._counts.clear()  # a new minute: forget everyone
            count = self._counts.get(user, 0)
            if count >= self._limit:
                return False
            self._counts[user] = count + 1
            return True


class TieredLimiter:
    def __init__(
        self, limiters: dict[str, RateLimiter], tier_of: Callable[[str], str]
    ) -> None:
        self._limiters = limiters
        self._tier_of = tier_of

    def allow(self, user: str) -> bool:
        return self._limiters[self._tier_of(user)].allow(user)
