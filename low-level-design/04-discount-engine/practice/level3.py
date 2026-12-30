"""Level 3: a case for an offer.

UpTo holds one offer and a limit. Ask it how much comes off, and it asks the
offer inside. It never answers with more than the limit.

    UpTo(PercentOff(Decimal("10")), Decimal("120"))

Don't change any other class.

Then run:  python check.py 3
"""

from decimal import Decimal

from cart import Cart
from offers import Offer


class UpTo(Offer):
    def __init__(self, inner: Offer, most: Decimal) -> None:
        raise NotImplementedError  # delete this line and write your code

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        raise NotImplementedError  # delete this line and write your code
