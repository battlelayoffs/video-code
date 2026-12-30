"""The final version: offers that can be grouped and wrapped."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from step4_simple import ZERO, Cart, CartItem, to_paise


class Offer(ABC):
    @abstractmethod
    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        """Money off, never more than `price`: what is left to pay."""


# Three plain offers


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


# Two groups. A group of offers is also an offer.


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


# Two decorators. Each wraps one offer, and is also an offer.


class OnlyBetween(Offer):
    def __init__(
        self,
        inner: Offer,
        first: date,
        last: date,
        today: Callable[[], date] = date.today,
    ) -> None:
        if last < first:
            raise ValueError("The last day is before the first")
        self._inner = inner
        self._first = first
        self._last = last
        self._today = today

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        if self._first <= self._today() <= self._last:
            return self._inner.amount_off(cart, price)
        return ZERO


class UpTo(Offer):
    def __init__(self, inner: Offer, most: Decimal) -> None:
        if most < ZERO:
            raise ValueError("The cap can't be below 0")
        self._inner = inner
        self._most = most

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        return min(self._inner.amount_off(cart, price), self._most)


@dataclass(frozen=True)
class Receipt:
    subtotal: Decimal
    off: Decimal
    total: Decimal


class Checkout:
    def __init__(self, offer: Offer) -> None:
        self._offer = offer

    def price(self, cart: Cart) -> Receipt:
        subtotal = to_paise(cart.subtotal)
        off = self._offer.amount_off(cart, subtotal)
        # Round once. Work the other number out, so the receipt adds up.
        total = to_paise(subtotal - off)
        return Receipt(subtotal, subtotal - total, total)
