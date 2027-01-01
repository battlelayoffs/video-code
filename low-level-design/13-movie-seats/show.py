"""The seats of one show. This is the only place where they change."""

import threading
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta


class SeatTaken(Exception):
    pass


@dataclass(frozen=True)
class Hold:
    customer: str
    until: datetime


class Show:
    def __init__(
        self, seats: dict[str, str], clock: Callable[[], datetime],
        hold_for: timedelta = timedelta(minutes=10),
    ) -> None:
        self._kinds = seats  # seat -> "normal" or "vip"
        self._clock = clock
        self._hold_for = hold_for
        self._holds: dict[str, Hold] = {}
        self._sold: dict[str, str] = {}
        self._lock = threading.Lock()

    def kind(self, seat: str) -> str:
        return self._kinds[seat]

    def owner(self, seat: str) -> str | None:
        """Who has this seat right now: bought it, or is holding it."""
        if seat in self._sold:
            return self._sold[seat]
        hold = self._holds.get(seat)
        if hold is not None and self._clock() < hold.until:
            return hold.customer
        return None

    def hold(self, seats: list[str], customer: str) -> None:
        with self._lock:
            for seat in seats:  # look at all of them first
                free_for_me = self.owner(seat) in (None, customer)
                if seat in self._sold or not free_for_me:
                    raise SeatTaken(seat)
            until = self._clock() + self._hold_for
            for seat in seats:  # then take all of them
                self._holds[seat] = Hold(customer, until)

    def sell(self, seats: list[str], customer: str) -> None:
        with self._lock:
            for seat in seats:
                if seat in self._sold or self.owner(seat) != customer:
                    raise SeatTaken(seat)
            for seat in seats:
                self._sold[seat] = customer
                del self._holds[seat]
