"""Our answer to level 4."""

from decimal import Decimal

from cart import ZERO, Cart
from offers import Offer


class NeverMoreThan(Offer):
    def __init__(self, inner: Offer, percent: Decimal) -> None:
        if not ZERO <= percent <= 100:
            raise ValueError("Percent must be from 0 to 100")
        self._inner = inner
        self._percent = percent

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        most = price * self._percent / 100
        return min(self._inner.amount_off(cart, price), most)
