"""Our answer to level 1."""

from decimal import Decimal

from cart import Cart, to_paise


def total(cart: Cart) -> Decimal:
    price = cart.subtotal
    for item in cart.items:  # buy 2 shirts, get 1 free
        if item.name == "shirt":
            price -= item.quantity // 3 * item.price
    price -= price * 10 / 100  # 10% off
    if price >= 1000:  # 200 off when you spend 1,000
        price -= 200
    return to_paise(price)
