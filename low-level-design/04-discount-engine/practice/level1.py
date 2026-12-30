"""Level 1: make it work.

Three offers, always in this order:
1. Buy 2 shirts, get 1 free (the item's name is "shirt")
2. 10% off what is left
3. 200 off, if 1,000 or more is still left

You have:  cart.subtotal, cart.items, item.name, item.price, item.quantity
           to_paise(amount) rounds to two places, and exactly half goes up.
           Use it instead of round(), which sends half to the even digit.

Then run:  python check.py 1
"""

from cart import Cart, to_paise


def total(cart: Cart):
    raise NotImplementedError  # delete this line and write your code
