"""Step 4: the simple version. Store a parcel, pick it up. No time limit yet."""

from __future__ import annotations

import random
from dataclasses import dataclass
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


@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    size: Size


@dataclass
class Locker:
    locker_id: str
    size: Size
    parcel: Parcel | None = None

    @property
    def is_free(self) -> bool:
        return self.parcel is None

    def fits(self, parcel: Parcel) -> bool:
        return self.size >= parcel.size

    def store(self, parcel: Parcel) -> None:
        if not self.is_free:
            raise LockerError(f"{self.locker_id} is full")
        self.parcel = parcel

    def empty(self) -> Parcel:
        if self.parcel is None:
            raise LockerError(f"{self.locker_id} is empty")
        parcel, self.parcel = self.parcel, None
        return parcel


def random_code() -> str:
    return f"{random.randrange(1_000_000):06d}"


class LockerStation:
    def __init__(self, lockers: list[Locker]) -> None:
        # Smallest first, so the first locker that fits is the best fit.
        self._lockers = sorted(lockers, key=lambda one: one.size)
        self._locker_by_code: dict[str, Locker] = {}

    def deposit(self, parcel: Parcel) -> str:
        locker = self._smallest_free_locker(parcel)
        code = random_code()
        locker.store(parcel)
        self._locker_by_code[code] = locker
        return code

    def pick_up(self, code: str) -> Parcel:
        locker = self._locker_by_code.pop(code, None)
        if locker is None:
            raise WrongCodeError("No parcel for this code")
        return locker.empty()

    def _smallest_free_locker(self, parcel: Parcel) -> Locker:
        for locker in self._lockers:
            if locker.is_free and locker.fits(parcel):
                return locker
        raise NoLockerError(f"No free locker fits {parcel.parcel_id}")
