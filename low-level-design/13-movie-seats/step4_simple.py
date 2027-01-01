"""The simple version: is it free? Pay. Sold."""

from collections.abc import Callable


class SimpleShow:
    def __init__(self, seats: list[str]) -> None:
        self.sold_to: dict[str, str | None] = {seat: None for seat in seats}

    def is_free(self, seat: str) -> bool:
        return self.sold_to[seat] is None

    def buy(self, seat: str, customer: str, pay: Callable[[], None]) -> bool:
        if not self.is_free(seat):
            return False
        pay()  # this can take a minute
        self.sold_to[seat] = customer
        return True
