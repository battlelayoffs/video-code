"""Our answer to level 2. It works, and nobody wants to touch it again."""

from datetime import date
from decimal import Decimal

from cart import ZERO, Cart, to_paise


def total(cart: Cart, today: date, best_only: bool = False) -> Decimal:
    price = cart.subtotal
    free = ZERO
    if date(2026, 12, 1) <= today <= date(2026, 12, 15):
        for item in cart.items:
            if item.name == "shirt":
                free += item.quantity // 3 * item.price
    if best_only:
        percent = min(price * 10 / 100, Decimal("120"))
        flat = 200 if price >= 1000 else 0
        return to_paise(price - max(free, percent, flat))
    price -= free
    price -= min(price * 10 / 100, Decimal("120"))
    if price >= 1000:
        price -= 200
    return to_paise(price)
