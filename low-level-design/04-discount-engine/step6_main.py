"""The hook, then the best offer, before and after 15 December."""

from datetime import date
from decimal import Decimal

from discount_engine import (
    BestOf, BuyGetFree, FlatOff, InOrder, OnlyBetween, PercentOff, UpTo,
)
from step4_simple import Cart, CartItem
from step6_checkout import Checkout

ten = PercentOff(Decimal("10"))
flat = FlatOff(Decimal("200"), minimum=Decimal("1000"))
free_shirt = BuyGetFree("shirt", buy=2, free=1)

bag = Cart((CartItem("bag", Decimal("1100"), 1),))
shirts = Cart((CartItem("shirt", Decimal("500"), 3),))


def best_offer(day: date) -> BestOf:
    first, last = date(2026, 12, 1), date(2026, 12, 15)
    return BestOf([
        OnlyBetween(free_shirt, first, last, today=lambda: day),
        UpTo(ten, Decimal("120")),
        flat,
    ])


if __name__ == "__main__":
    print("10% first:", Checkout(InOrder([ten, flat])).price(bag).total)
    print("200 first:", Checkout(InOrder([flat, ten])).price(bag).total)
    for day in (date(2026, 12, 15), date(2026, 12, 16)):
        receipt = Checkout(best_offer(day)).price(shirts)
        print(f"{day:%d %b}:   ", receipt.total)
