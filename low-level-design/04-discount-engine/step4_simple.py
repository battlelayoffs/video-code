"""The simplest version that works: three offers, one function."""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

ZERO = Decimal("0")


def to_paise(amount: Decimal) -> Decimal:
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class CartItem:
    name: str
    price: Decimal
    quantity: int

    def __post_init__(self) -> None:
        if self.quantity < 1 or self.price < ZERO:
            raise ValueError("Check the price and the quantity")


@dataclass(frozen=True)
class Cart:
    items: tuple[CartItem, ...]

    @property
    def subtotal(self) -> Decimal:
        return sum((i.price * i.quantity for i in self.items), ZERO)


def total(cart: Cart) -> Decimal:
    price = cart.subtotal
    for item in cart.items:  # buy 2 shirts, get 1 free
        if item.name == "shirt":
            price -= item.quantity // 3 * item.price
    price -= price * 10 / 100  # 10% off
    if price >= 1000:  # 200 off when you spend 1,000
        price -= 200
    return to_paise(price)
