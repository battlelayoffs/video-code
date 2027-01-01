"""The same three steps, but one request at a time. A bug is left."""

import threading
import time
from collections.abc import Callable


class LockedLimiter:
    def __init__(
        self, limit: int, window: float = 60,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._limit = limit
        self._window = window
        self._clock = clock
        self._lock = threading.Lock()
        self._counts: dict[str, tuple[int, int]] = {}

    def allow(self, user: str) -> bool:
        with self._lock:
            now = int(self._clock() // self._window)
            window, count = self._counts.get(user, (now, 0))
            if window != now:
                count = 0
            if count >= self._limit:
                return False
            self._counts[user] = (now, count + 1)
            return True
