"""The simple version: coins only."""


class SimpleMachine:
    def __init__(self, prices: dict[str, int], stock: dict[str, int]) -> None:
        self._prices = prices
        self._stock = stock
        self.paid = 0

    def insert(self, coin: int) -> None:
        self.paid += coin

    def choose(self, snack: str) -> str:
        if self._stock.get(snack, 0) == 0:
            return "Sold out"
        price = self._prices[snack]
        if self.paid < price:
            return f"Please add {price - self.paid}"
        change = self.paid - price
        self._stock[snack] -= 1
        self.paid = 0
        return f"{snack}, change {change}"

    def cancel(self) -> str:
        back, self.paid = self.paid, 0
        return f"Money back: {back}"
