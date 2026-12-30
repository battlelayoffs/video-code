"""Step 6, first fix: the clock is passed in, so a test can move time.

The test then shows a second problem: lockers are freed too early.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from step4_simple import (
    LockerError,
    NoLockerError,
    Parcel,
    Size,
    WrongCodeError,
    random_code,
)

MAX_WAIT = timedelta(days=3)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class Locker:
    locker_id: str
    size: Size
    parcel: Parcel | None = None
    stored_at: datetime | None = None

    @property
    def is_free(self) -> bool:
        return self.parcel is None

    def fits(self, parcel: Parcel) -> bool:
        return self.size >= parcel.size

    def store(self, parcel: Parcel, now: datetime) -> None:
        if not self.is_free:
            raise LockerError(f"{self.locker_id} is full")
        self.parcel = parcel
        self.stored_at = now

    def waited(self, now: datetime) -> timedelta:
        if self.stored_at is None:
            raise LockerError(f"{self.locker_id} is empty")
        return now - self.stored_at

    def empty(self) -> Parcel:
        if self.parcel is None:
            raise LockerError(f"{self.locker_id} is empty")
        parcel, self.parcel = self.parcel, None
        self.stored_at = None
        return parcel


class LockerStation:
    def __init__(
        self,
        lockers: list[Locker],
        clock: Callable[[], datetime] = utc_now,
    ) -> None:
        self._lockers = sorted(lockers, key=lambda one: one.size)
        self._locker_by_code: dict[str, Locker] = {}
        self._clock = clock

    def deposit(self, parcel: Parcel) -> str:
        locker = self._smallest_free_locker(parcel)
        code = random_code()
        locker.store(parcel, self._clock())
        self._locker_by_code[code] = locker
        return code

    def pick_up(self, code: str) -> Parcel:
        locker = self._locker_by_code.pop(code, None)
        if locker is None:
            raise WrongCodeError("No parcel for this code")
        return locker.empty()

    def return_expired(self) -> list[Parcel]:
        now = self._clock()
        expired = [
            code
            for code, locker in self._locker_by_code.items()
            if locker.waited(now) > MAX_WAIT
        ]
        return [self.pick_up(code) for code in expired]

    def _smallest_free_locker(self, parcel: Parcel) -> Locker:
        for locker in self._lockers:
            if locker.is_free and locker.fits(parcel):
                return locker
        raise NoLockerError(f"No free locker fits {parcel.parcel_id}")
