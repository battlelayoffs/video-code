"""Ready to use from level 3: the offers from step 6 of the video.

Don't open this before level 3. It gives away the design.
"""

from abc import ABC, abstractmethod
from decimal import Decimal

from cart import ZERO, Cart


class Offer(ABC):
    @abstractmethod
    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        """Money off, never more than `price`: what is left to pay."""


class PercentOff(Offer):
    def __init__(self, percent: Decimal) -> None:
        if not ZERO < percent <= 100:
            raise ValueError("Percent must be above 0, up to 100")
        self._percent = percent

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        return price * self._percent / 100


class FlatOff(Offer):
    def __init__(self, off: Decimal, minimum: Decimal) -> None:
        if off <= ZERO:
            raise ValueError("Amount off must be above 0")
        self._off = off
        self._minimum = minimum

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        if price < self._minimum:
            return ZERO
        return min(self._off, price)


class BuyGetFree(Offer):
    def __init__(self, name: str, buy: int, free: int) -> None:
        if buy < 1 or free < 1:
            raise ValueError("Buy and free must be at least 1")
        self._name = name
        self._buy = buy
        self._free = free

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        off = ZERO
        for item in cart.items:
            if item.name == self._name:
                groups = item.quantity // (self._buy + self._free)
                off += groups * self._free * item.price
        return min(off, price)


class InOrder(Offer):
    def __init__(self, offers: list[Offer]) -> None:
        self._offers = offers

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        left = price
        for offer in self._offers:
            left -= offer.amount_off(cart, left)
        return price - left


class BestOf(Offer):
    def __init__(self, offers: list[Offer]) -> None:
        self._offers = offers

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        amounts = [o.amount_off(cart, price) for o in self._offers]
        return max(amounts, default=ZERO)
