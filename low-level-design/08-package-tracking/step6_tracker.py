"""The tracker with listeners. It has a bug (step 7)."""

from listeners import Listener, Moved, Parcel
from step4_simple import NEXT, MoveError, Status


class Tracker:
    def __init__(self) -> None:
        self._parcels: dict[str, Parcel] = {}
        self._status: dict[str, Status] = {}
        self._listeners: list[Listener] = []

    def add(self, parcel: Parcel) -> None:
        self._parcels[parcel.parcel_id] = parcel
        self._status[parcel.parcel_id] = Status.ORDERED

    def listen(self, listener: Listener) -> None:
        self._listeners.append(listener)

    def status(self, parcel_id: str) -> Status:
        return self._status[parcel_id]

    def move(self, parcel_id: str, new: Status) -> None:
        old = self._status[parcel_id]
        if new not in NEXT[old]:
            raise MoveError(f"{old.value} -> {new.value}")
        self._status[parcel_id] = new
        self._tell(Moved(self._parcels[parcel_id], old, new))

    def _tell(self, moved: Moved) -> None:
        for listener in self._listeners:
            listener.heard(moved)
