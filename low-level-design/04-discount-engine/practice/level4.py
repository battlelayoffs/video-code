"""Level 4: the challenge from the end of the video.

Whatever the offers say, nobody gets more than 40% off the whole cart.
Write NeverMoreThan(inner, percent). Don't change any other class.

Hint: a group of offers is also an offer. Wrap NeverMoreThan around the whole
group, and `price` is the price of the whole cart.

Then run:  python check.py 4
"""

from decimal import Decimal

from cart import Cart
from offers import Offer


class NeverMoreThan(Offer):
    def __init__(self, inner: Offer, percent: Decimal) -> None:
        raise NotImplementedError  # delete this line and write your code

    def amount_off(self, cart: Cart, price: Decimal) -> Decimal:
        raise NotImplementedError  # delete this line and write your code
