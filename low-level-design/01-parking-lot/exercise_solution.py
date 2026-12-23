"""Your turn: the first 15 minutes are free, at any site, without editing any existing pricing."""

from datetime import datetime, timedelta

from parking_lot import PricingStrategy, Ticket


class FreeFirstMinutes(PricingStrategy):
    def __init__(self, inner: PricingStrategy, free_for: timedelta) -> None:
        self._inner = inner
        self._free_for = free_for

    def fee(self, ticket: Ticket, left_at: datetime) -> int:
        if left_at - ticket.entered_at <= self._free_for:
            return 0
        return self._inner.fee(ticket, left_at)
