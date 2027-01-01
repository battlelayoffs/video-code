"""The simple limiter with a short wait where the danger is.

Without the wait the same thing can happen, only rarely. That is worse:
you would never see it in a test.
"""

import time


class RacyLimiter:
    def __init__(self, limit: int) -> None:
        self._limit = limit
        self._counts: dict[str, int] = {}

    def allow(self, user: str) -> bool:
        count = self._counts.get(user, 0)  # read
        time.sleep(0.05)
        if count >= self._limit:  # decide
            return False
        self._counts[user] = count + 1  # write
        return True
