"""Ready to use: the cart, and rounding. You don't need to change this file."""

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
