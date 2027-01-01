"""Vans, opening hours and travel time. It has a bug (step 7)."""

from datetime import time, timedelta

from time_slot import TimeSlot


class NoVan(Exception):
    pass


class Closed(Exception):
    pass


class Depot:
    def __init__(
        self, vans: list[str], opens: time = time(9), closes: time = time(18),
        travel: timedelta = timedelta(minutes=30),
    ) -> None:
        self._booked: dict[str, list[TimeSlot]] = {van: [] for van in vans}
        self._opens = opens
        self._closes = closes
        self._travel = travel

    def book(self, slot: TimeSlot) -> str:
        slot = slot.wider(self._travel)
        self._check_hours(slot)
        for van, booked in self._booked.items():
            if not any(slot.overlaps(other) for other in booked):
                booked.append(slot)
                return van
        raise NoVan("No van is free then")

    def _check_hours(self, slot: TimeSlot) -> None:
        same_day = slot.start.date() == slot.end.date()
        if (not same_day or slot.start.time() < self._opens
                or slot.end.time() > self._closes):
            raise Closed(f"We deliver from {self._opens} to {self._closes}")
