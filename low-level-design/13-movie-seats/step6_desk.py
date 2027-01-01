"""One door for every screen. It has a bug (step 7)."""

from fakes import Bank
from show import Show


class BookingDesk:
    def __init__(self, show: Show, prices: dict[str, int], bank: Bank) -> None:
        self._show = show
        self._prices = prices
        self._bank = bank

    def choose(self, seats: list[str], customer: str) -> int:
        self._show.hold(seats, customer)
        return self.total(seats)

    def pay(self, seats: list[str], customer: str) -> None:
        self._bank.charge(customer, self.total(seats))
        self._show.sell(seats, customer)

    def total(self, seats: list[str]) -> int:
        return sum(self._prices[self._show.kind(seat)] for seat in seats)
