"""The final design: prices are passed in, electric cars are one table line, free spots are heaps."""

# What we agreed before writing any class:
# 1. Bigger spot only if the right size is full.
# 2. Round up to whole hours. Minimum 1 hour.
# 3. Lot full: raise a clear error.
# 4. Payments are out of scope.

import heapq
import math
from abc import ABC, abstractmethod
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


class PricingStrategy(ABC):
    @abstractmethod
    def fee(self, ticket: Ticket, left_at: datetime) -> int:
        """The fee in whole rupees."""


class HourlyPricing(PricingStrategy):
    def __init__(self, rate_per_hour: dict[VehicleType, int]) -> None:
        self._rate_per_hour = rate_per_hour

    def fee(self, ticket: Ticket, left_at: datetime) -> int:
        seconds = (left_at - ticket.entered_at).total_seconds()
        hours = max(1, math.ceil(seconds / 3600))
        return hours * self._rate_per_hour[ticket.vehicle_type]


class DailyPricing(PricingStrategy):
    def __init__(self, rate_per_day: int) -> None:
        self._rate_per_day = rate_per_day

    def fee(self, ticket: Ticket, left_at: datetime) -> int:
        seconds = (left_at - ticket.entered_at).total_seconds()
        days = max(1, math.ceil(seconds / 86400))
        return days * self._rate_per_day


class FlatPricing(PricingStrategy):
    def __init__(self, price: int) -> None:
        self._price = price

    def fee(self, ticket: Ticket, left_at: datetime) -> int:
        return self._price


class ParkingLot:
    def __init__(
        self,
        spots: list[Spot],
        pricing: PricingStrategy,
        clock: Callable[[], datetime] = datetime.now,
    ) -> None:
        # One heap per spot type. The smallest (floor, spot_id) always comes out first.
        self._free: dict[SpotType, list[tuple[int, str, Spot]]] = {t: [] for t in SpotType}
        for spot in spots:
            self._release(spot)
        self._tickets: dict[int, Ticket] = {}
        self._parked_plates: set[str] = set()
        self._next_id = 1
        self._pricing = pricing
        self._clock = clock

    def park(self, plate: str, vehicle_type: VehicleType) -> Ticket:
        if plate in self._parked_plates:
            raise AlreadyParkedError(plate)
        now = self._clock()
        spot = self._take_spot(vehicle_type)
        ticket = Ticket(self._next_id, plate, vehicle_type, spot, now)
        self._tickets[ticket.ticket_id] = ticket
        self._parked_plates.add(plate)
        self._next_id += 1
        return ticket

    def leave(self, ticket_id: int) -> int:
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            raise UnknownTicketError(ticket_id)
        fee = self._pricing.fee(ticket, self._clock())  # may fail, so it runs first
        del self._tickets[ticket_id]
        self._parked_plates.remove(ticket.plate)
        self._release(ticket.spot)
        return fee

    def _take_spot(self, vehicle_type: VehicleType) -> Spot:
        for spot_type in ALLOWED_SPOTS[vehicle_type]:
            if self._free[spot_type]:
                return heapq.heappop(self._free[spot_type])[2]
        raise LotFullError(vehicle_type.value)

    def _release(self, spot: Spot) -> None:
        heapq.heappush(self._free[spot.spot_type], (spot.floor, spot.spot_id, spot))
