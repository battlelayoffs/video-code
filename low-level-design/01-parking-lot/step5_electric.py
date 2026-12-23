"""Step 5, change 1: electric cars. Step 4 plus four lines of data; no logic changed."""

# What we agreed before writing any class:
# 1. Bigger spot only if the right size is full.
# 2. Round up to whole hours. Minimum 1 hour.
# 3. Lot full: raise a clear error.
# 4. Payments are out of scope.

import math
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class VehicleType(Enum):
    BIKE = "bike"
    CAR = "car"
    TRUCK = "truck"
    ELECTRIC_CAR = "electric car"


class SpotType(Enum):
    SMALL = "small"
    REGULAR = "regular"
    LARGE = "large"
    CHARGING = "charging"


# Which spots each vehicle may use, best choice first.
ALLOWED_SPOTS = {
    VehicleType.BIKE: [SpotType.SMALL, SpotType.REGULAR, SpotType.LARGE],
    VehicleType.CAR: [SpotType.REGULAR, SpotType.LARGE],
    VehicleType.TRUCK: [SpotType.LARGE],
    VehicleType.ELECTRIC_CAR: [SpotType.CHARGING, SpotType.REGULAR, SpotType.LARGE],
}

RATE_PER_HOUR = {
    VehicleType.BIKE: 10,
    VehicleType.CAR: 20,
    VehicleType.TRUCK: 50,
    VehicleType.ELECTRIC_CAR: 25,
}


@dataclass(frozen=True)
class Spot:
    spot_id: str
    floor: int
    spot_type: SpotType


@dataclass(frozen=True)
class Ticket:
    ticket_id: int
    plate: str
    vehicle_type: VehicleType
    spot: Spot
    entered_at: datetime


class ParkingError(Exception):
    """Parent of every parking error, so a caller can catch them all at once."""


class LotFullError(ParkingError):
    pass


class AlreadyParkedError(ParkingError):
    pass


class UnknownTicketError(ParkingError):
    pass


class ParkingLot:
    def __init__(self, spots: list[Spot], clock: Callable[[], datetime] = datetime.now) -> None:
        self._free = sorted(spots, key=lambda spot: (spot.floor, spot.spot_id))
        self._tickets: dict[int, Ticket] = {}
        self._next_id = 1
        self._clock = clock

    def park(self, plate: str, vehicle_type: VehicleType) -> Ticket:
        if any(ticket.plate == plate for ticket in self._tickets.values()):
            raise AlreadyParkedError(plate)
        spot = self._find_spot(vehicle_type)
        ticket = Ticket(
            self._next_id, plate, vehicle_type, spot, self._clock()
        )
        self._free.remove(spot)
        self._tickets[ticket.ticket_id] = ticket
        self._next_id += 1
        return ticket

    def leave(self, ticket_id: int) -> int:
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            raise UnknownTicketError(ticket_id)
        seconds = (self._clock() - ticket.entered_at).total_seconds()
        hours = max(1, math.ceil(seconds / 3600))
        fee = hours * RATE_PER_HOUR[ticket.vehicle_type]
        del self._tickets[ticket_id]
        self._free.append(ticket.spot)
        self._free.sort(key=lambda spot: (spot.floor, spot.spot_id))
        return fee

    def _find_spot(self, vehicle_type: VehicleType) -> Spot:
        for spot_type in ALLOWED_SPOTS[vehicle_type]:
            for spot in self._free:
                if spot.spot_type == spot_type:
                    return spot
        raise LotFullError(vehicle_type.value)
