"""Step 7, the bug hunt: the ticket and the spot are gone before the fee is known."""

from parking_lot import ParkingLot, UnknownTicketError


class UnpaidLot(ParkingLot):
    def leave(self, ticket_id: int) -> int:
        ticket = self._tickets.get(ticket_id)
        if ticket is None:
            raise UnknownTicketError(ticket_id)
        del self._tickets[ticket_id]
        self._parked_plates.remove(ticket.plate)
        self._release(ticket.spot)
        return self._pricing.fee(ticket, self._clock())
