"""The final desk: hold first, then charge, and refund if it goes wrong."""

import step6_desk
from show import SeatTaken


class BookingDesk(step6_desk.BookingDesk):
    def pay(self, seats: list[str], customer: str) -> None:
        self._show.hold(seats, customer)  # still ours? ten fresh minutes
        amount = self.total(seats)
        self._bank.charge(customer, amount)
        try:
            self._show.sell(seats, customer)
        except SeatTaken:
            self._bank.refund(customer, amount)
            raise
