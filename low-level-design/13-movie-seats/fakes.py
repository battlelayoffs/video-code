"""A clock we can move, and a bank that only remembers."""

from datetime import datetime, timedelta


class FakeClock:
    def __init__(self) -> None:
        self.now = datetime(2027, 1, 15, 18, 0)

    def __call__(self) -> datetime:
        return self.now

    def skip(self, **how_long: float) -> None:
        self.now += timedelta(**how_long)


class Refused(Exception):
    pass


class Bank:
    def __init__(self) -> None:
        self.taken: dict[str, int] = {}

    def charge(self, customer: str, amount: int) -> None:
        self.taken[customer] = self.taken.get(customer, 0) + amount

    def refund(self, customer: str, amount: int) -> None:
        self.taken[customer] -= amount
