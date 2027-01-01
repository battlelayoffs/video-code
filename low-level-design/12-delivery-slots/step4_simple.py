"""The simple version. It asks two questions, and forgets a third."""

from datetime import datetime

Slot = tuple[datetime, datetime]


def is_inside(moment: datetime, slot: Slot) -> bool:
    start, end = slot
    return start < moment < end


class SimpleVan:
    def __init__(self) -> None:
        self._booked: list[Slot] = []

    def book(self, start: datetime, end: datetime) -> bool:
        for slot in self._booked:
            if is_inside(start, slot) or is_inside(end, slot):
                return False
        self._booked.append((start, end))
        return True
