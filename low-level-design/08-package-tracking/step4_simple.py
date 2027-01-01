"""The simple version: a table of allowed moves, and one text message."""

from collections.abc import Callable
from enum import Enum


class Status(Enum):
    ORDERED = "ordered"
    SHIPPED = "shipped"
    IN_VAN = "in the van"
    DELIVERED = "delivered"
    RETURNED = "returned"


NEXT = {
    Status.ORDERED: {Status.SHIPPED},
    Status.SHIPPED: {Status.IN_VAN},
    Status.IN_VAN: {Status.DELIVERED, Status.RETURNED},
    Status.DELIVERED: {Status.RETURNED},
    Status.RETURNED: set(),
}


class MoveError(Exception):
    """This parcel can't go from here to there."""


class SimpleTracker:
    def __init__(self, send_sms: Callable[[str, str], None]) -> None:
        self._send_sms = send_sms
        self._status: dict[str, Status] = {}

    def add(self, parcel: str) -> None:
        self._status[parcel] = Status.ORDERED

    def status(self, parcel: str) -> Status:
        return self._status[parcel]

    def move(self, parcel: str, new: Status) -> None:
        old = self._status[parcel]
        if new not in NEXT[old]:
            raise MoveError(f"{old.value} -> {new.value}")
        self._send_sms(parcel, f"Your parcel is {new.value}")
        self._status[parcel] = new
