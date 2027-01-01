"""The final depot: keep the real slot, widen only to compare."""

from datetime import time, timedelta

from step6_depot import Closed, NoVan
from time_slot import TimeSlot


class Depot:
    def __init__(
        self, vans: list[str], opens: time = time(9), closes: time = time(18),
        travel: timedelta = timedelta(minutes=30),
    ) -> None:
        if travel < timedelta(0):
            raise ValueError("Travel time can't be below zero")
        self._booked: dict[str, list[TimeSlot]] = {van: [] for van in vans}
        self._opens = opens
        self._closes = closes
        self._travel = travel

    def book(self, slot: TimeSlot) -> str:
        self._check_hours(slot)
        for van in self._booked:
            if self._is_free(van, slot):
                self._booked[van].append(slot)
                return van
        raise NoVan("No van is free then")

    def cancel(self, van: str, slot: TimeSlot) -> None:
        self._booked[van].remove(slot)

    def booked(self, van: str) -> list[TimeSlot]:
        return sorted(self._booked[van], key=lambda slot: slot.start)

    def _is_free(self, van: str, slot: TimeSlot) -> bool:
        needed = slot.wider(self._travel)
        return not any(needed.overlaps(b) for b in self._booked[van])

    def _check_hours(self, slot: TimeSlot) -> None:
        same_day = slot.start.date() == slot.end.date()
        if (not same_day or slot.start.time() < self._opens
                or slot.end.time() > self._closes):
            raise Closed(f"We deliver from {self._opens} to {self._closes}")
