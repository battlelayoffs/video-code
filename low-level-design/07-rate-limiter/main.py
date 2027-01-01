"""Limit 10, fifty requests: one by one, together, and with a lock."""

from all_at_once import all_at_once
from fake_clock import FakeClock
from rate_limiter import RateLimiter
from step5_race import RacyLimiter
from step6_lock import LockedLimiter

if __name__ == "__main__":
    limiter = RacyLimiter(10)
    print("One by one:", sum(limiter.allow("U1") for _ in range(50)))
    print("Together:  ", all_at_once(RacyLimiter(10).allow))
    print("With a lock:", all_at_once(RateLimiter(10).allow))
    for kind in (LockedLimiter, RateLimiter):
        clock = FakeClock()
        limiter = kind(10, clock=clock)
        for n in range(100_000):
            clock.now = n  # 100,000 users, one a second, once each
            limiter.allow(f"U{n}")
        print(kind.__name__, "still remembers", len(limiter._counts))
