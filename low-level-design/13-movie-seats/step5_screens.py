"""Three screens, and each one knows every step. Can you spot the odd one?"""

from fakes import Bank
from show import Show

PRICES = {"normal": 250, "vip": 500}


def website(show: Show, bank: Bank, seats: list[str], customer: str) -> None:
    show.hold(seats, customer)
    bank.charge(customer, sum(PRICES[show.kind(s)] for s in seats))
    show.sell(seats, customer)


def phone_app(show: Show, bank: Bank, seats: list[str], customer: str) -> None:
    show.hold(seats, customer)
    bank.charge(customer, sum(PRICES[show.kind(s)] for s in seats))
    show.sell(seats, customer)


def ticket_counter(
    show: Show, bank: Bank, seats: list[str], customer: str
) -> None:
    show.hold(seats, customer)
    bank.charge(customer, 250 * len(seats))
    show.sell(seats, customer)
