"""Our answer to level 3."""

from decimal import Decimal

from cart import ZERO, Cart
from offers import Offer


class UpTo(Offer):
    def __init__(self, inner: Offer, most: Decimal) -> None:
        if most < ZERO:
            raise ValueError("The cap can't be below 0")
        self._inner = inner
        self._most = most

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        return min(self._inner.amount_off(cart, price), self._most)
