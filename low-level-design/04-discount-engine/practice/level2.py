"""Level 2: the requirement changes, three times.

1. The free shirt runs only from 1 to 15 December 2026 (both days count)
2. 10% off, but never more than 120
3. When best_only is True, the customer gets only the best of the three offers

total() below is our answer to level 1. Change it. Count how often you have
to touch the same function.

Then run:  python check.py 2
"""

from datetime import date
from decimal import Decimal

from cart import ZERO, Cart, to_paise


def total(cart: Cart, today: date, best_only: bool = False) -> Decimal:
    price = cart.subtotal
    for item in cart.items:  # buy 2 shirts, get 1 free
        if item.name == "shirt":
            price -= item.quantity // 3 * item.price
    price -= price * 10 / 100  # 10% off
    if price >= 1000:  # 200 off when you spend 1,000
        price -= 200
    return to_paise(price)
