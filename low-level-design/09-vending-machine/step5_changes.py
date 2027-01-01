"""Cards, added the obvious way: every button asks how you are paying."""


class FlagMachine:
    def __init__(self, prices: dict[str, int]) -> None:
        self._prices = prices
        self.paid = 0
        self.card = False

    def insert(self, coin: int) -> str:
        if self.card:
            return f"Coin back: {coin}"
        self.paid += coin
        return f"Paid {self.paid}"

    def tap(self) -> str:
        if self.paid > 0:
            return "Take your coins first"
        self.card = True
        return "Card ready"

    def choose(self, snack: str) -> str:
        price = self._prices[snack]
        if self.card:
            self.card = False
            return f"{snack}, {price} from your card"
        if self.paid < price:
            return f"Please add {price - self.paid}"
        change, self.paid = self.paid - price, 0
        return f"{snack}, change {change}"

    def cancel(self) -> str:
        if self.card:
            self.card = False
            return "Card released"
        back, self.paid = self.paid, 0
        return f"Money back: {back}"
