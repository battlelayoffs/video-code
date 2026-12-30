"""The final version: a parcel locker station."""

from __future__ import annotations

import secrets
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import IntEnum


class Size(IntEnum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3


class LockerError(Exception):
    """Anything that can go wrong at a station."""


class NoLockerError(LockerError):
    """No free locker is big enough."""


class WrongCodeError(LockerError):
    """No parcel is waiting for this code."""


class ExpiredCodeError(LockerError):
    """The code is right, but the pickup time is over."""


@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    size: Size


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


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def random_code() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


class LockerStation:
    MAX_WAIT = timedelta(days=3)
    MAX_TRIES = 100

    def __init__(
        self,
        lockers: list[Locker],
        clock: Callable[[], datetime] = utc_now,
        new_code: Callable[[], str] = random_code,
    ) -> None:
        # Smallest first, so the first locker that fits is the best fit.
        self._lockers = sorted(lockers, key=lambda one: one.size)
        self._locker_by_code: dict[str, Locker] = {}
        self._clock = clock
        self._new_code = new_code

    def deposit(self, parcel: Parcel) -> str:
        locker = self._smallest_free_locker(parcel)
        code = self._unused_code()  # can fail, so it goes first
        locker.store(parcel, self._clock())
        self._locker_by_code[code] = locker
        return code

    def pick_up(self, code: str) -> Parcel:
        locker = self._locker_by_code.get(code)
        if locker is None:
            raise WrongCodeError("No parcel for this code")
        if self._is_expired(locker):
            raise ExpiredCodeError("Pickup time is over")
        del self._locker_by_code[code]
        return locker.empty()

    def take_next_expired(self) -> Parcel | None:
        """Open one expired locker, driver present."""
        for code, locker in self._locker_by_code.items():
            if self._is_expired(locker):
                del self._locker_by_code[code]
                return locker.empty()
        return None

    def _is_expired(self, locker: Locker) -> bool:
        return locker.waited(self._clock()) > self.MAX_WAIT

    def _smallest_free_locker(self, parcel: Parcel) -> Locker:
        for locker in self._lockers:
            if locker.is_free and locker.fits(parcel):
                return locker
        raise NoLockerError(f"No free locker fits {parcel.parcel_id}")

    def _unused_code(self) -> str:
        for _ in range(self.MAX_TRIES):
            code = self._new_code()
            if code not in self._locker_by_code:
                return code
        raise LockerError("Could not make an unused code")
