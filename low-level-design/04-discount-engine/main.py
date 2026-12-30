"""One small cart, two checkouts: the bug, then the fix."""

from decimal import Decimal

import step6_checkout
from discount_engine import Checkout, PercentOff
from step4_simple import Cart, CartItem

if __name__ == "__main__":
    pen = Cart((CartItem("pen", Decimal("10.10"), 1),))
    five = PercentOff(Decimal("5"))
    for checkout in (step6_checkout.Checkout(five), Checkout(five)):
        r = checkout.price(pen)
        print(f"{r.subtotal} - {r.off} = {r.total}?", end="  ")
        print("Adds up:", r.off + r.total == r.subtotal)
