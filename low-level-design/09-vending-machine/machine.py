"""The final machine: the buttons ask whatever state it is in."""

from collections.abc import Callable

from change import CoinTube
from states import Ready, State


class Machine:
    def __init__(
        self, prices: dict[str, int], stock: dict[str, int],
        box: dict[int, int], chain: CoinTube,
        charge_card: Callable[[int], bool],
    ) -> None:
        self._prices = prices
        self._stock = stock
        self._box = box
        self._chain = chain
        self.charge_card = charge_card
        self.state: State = Ready(self)

    # The buttons

    def insert(self, coin: int) -> str:
        return self.state.insert(coin)

    def tap(self) -> str:
        return self.state.tap()

    def choose(self, snack: str) -> str:
        return self.state.choose(snack)

    def cancel(self) -> str:
        return self.state.cancel()

    # What the states can ask for

    def price(self, snack: str) -> int:
        return self._prices[snack]

    def has(self, snack: str) -> bool:
        return self._stock.get(snack, 0) > 0

    def drop(self, snack: str) -> str:
        self._stock[snack] -= 1
        return snack

    def take_coin(self, coin: int) -> None:
        self._box[coin] = self._box.get(coin, 0) + 1

    def return_coins(self, coins: list[int]) -> None:
        for coin in coins:
            self._box[coin] -= 1

    def give_change(self, amount: int) -> list[int] | None:
        coins = [] if amount == 0 else self._chain.give(amount, self._box)
        if coins is not None:
            self.return_coins(coins)
        return coins
