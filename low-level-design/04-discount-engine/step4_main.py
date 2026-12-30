"""Two carts through the simple version."""

from decimal import Decimal

from step4_simple import Cart, CartItem, total

if __name__ == "__main__":
    bag = Cart((CartItem("bag", Decimal("1100"), 1),))
    shirts = Cart((CartItem("shirt", Decimal("500"), 3),))
    print("Bag:   ", total(bag))
    print("Shirts:", total(shirts))
