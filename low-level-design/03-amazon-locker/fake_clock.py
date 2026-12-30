"""A clock for tests. It moves only when we tell it to."""

from datetime import datetime, timedelta, timezone


class FakeClock:
    def __init__(self) -> None:
        self.now = datetime(2027, 1, 4, 9, 0, tzinfo=timezone.utc)

    def __call__(self) -> datetime:  # lets us write clock()
        return self.now

    def forward(self, **time: float) -> None:
        self.now += timedelta(**time)
