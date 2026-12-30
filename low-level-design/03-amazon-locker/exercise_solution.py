"""Your turn: three wrong codes in a row block the keypad for 5 minutes.

No existing class changes. The keypad stands in front of the station.
A pickup sets the count back to zero. An expired code is not a guess,
so it leaves the count as it was.
"""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime, timedelta

from locker_station import (
    LockerError,
    LockerStation,
    Parcel,
    WrongCodeError,
    utc_now,
)


class KeypadBlockedError(LockerError):
    """Too many wrong codes. Wait and try again."""


class Keypad:
    MAX_WRONG = 3
    BLOCK_TIME = timedelta(minutes=5)

    def __init__(
        self,
        station: LockerStation,
        clock: Callable[[], datetime] = utc_now,
    ) -> None:
        self._station = station
        self._clock = clock
        self._wrong_in_a_row = 0
        self._blocked_until: datetime | None = None

    def enter(self, code: str) -> Parcel:
        now = self._clock()
        if self._blocked_until and now < self._blocked_until:
            raise KeypadBlockedError("Wait before trying again")
        try:
            parcel = self._station.pick_up(code)
        except WrongCodeError:
            self._wrong_in_a_row += 1
            if self._wrong_in_a_row == self.MAX_WRONG:
                self._blocked_until = now + self.BLOCK_TIME
                self._wrong_in_a_row = 0
            raise
        self._wrong_in_a_row = 0
        return parcel
