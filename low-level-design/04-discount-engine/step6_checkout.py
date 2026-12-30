"""The first checkout. It looks fine, and it has a bug (step 7)."""

from discount_engine import Offer, Receipt
from step4_simple import Cart, to_paise


class Checkout:
    def __init__(self, offer: Offer) -> None:
        self._offer = offer

    def price(self, cart: Cart) -> Receipt:
        subtotal = cart.subtotal
        off = self._offer.amount_off(cart, subtotal)
        return Receipt(
            to_paise(subtotal), to_paise(off), to_paise(subtotal - off)
        )
