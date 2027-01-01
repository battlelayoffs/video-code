"""The simple version: count each user's requests in this minute."""

import time
from collections.abc import Callable


class SimpleLimiter:
    def __init__(
        self, limit: int, window: float = 60,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._limit = limit
        self._window = window
        self._clock = clock
        self._counts: dict[str, tuple[int, int]] = {}

    def allow(self, user: str) -> bool:
        now = int(self._clock() // self._window)  # which minute is it?
        window, count = self._counts.get(user, (now, 0))
        if window != now:
            count = 0  # a new minute, a new count
        if count >= self._limit:
            return False
        self._counts[user] = (now, count + 1)
        return True
