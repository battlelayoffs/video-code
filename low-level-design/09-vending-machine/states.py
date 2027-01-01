"""One class for each way the machine can feel. Same buttons in each."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from machine import Machine


class State(ABC):
    def __init__(self, machine: Machine) -> None:
        self._machine = machine

    @abstractmethod
    def insert(self, coin: int) -> str: ...

    @abstractmethod
    def tap(self) -> str: ...

    @abstractmethod
    def choose(self, snack: str) -> str: ...

    @abstractmethod
    def cancel(self) -> str: ...


class Ready(State):
    def insert(self, coin: int) -> str:
        self._machine.state = HasCoins(self._machine)
        return self._machine.state.insert(coin)

    def tap(self) -> str:
        self._machine.state = HasCard(self._machine)
        return "Card ready"

    def choose(self, snack: str) -> str:
        return f"That's {self._machine.price(snack)}. Coins or card?"

    def cancel(self) -> str:
        return "Nothing to give back"


class HasCoins(State):
    def __init__(self, machine: Machine) -> None:
        super().__init__(machine)
        self._coins: list[int] = []

    def insert(self, coin: int) -> str:
        self._coins.append(coin)
        self._machine.take_coin(coin)
        return f"Paid {sum(self._coins)}"

    def tap(self) -> str:
        return "Take your coins first"

    def choose(self, snack: str) -> str:
        missing = self._machine.price(snack) - sum(self._coins)
        if missing > 0:
            return f"Please add {missing}"
        if not self._machine.has(snack):
            return "Sold out"
        change = self._machine.give_change(-missing)
        if change is None:
            return "No change. Press cancel for your coins"
        self._machine.state = Ready(self._machine)
        return self._machine.drop(snack) + f", change {change}"

    def cancel(self) -> str:
        self._machine.return_coins(self._coins)
        self._machine.state = Ready(self._machine)
        return f"Coins back: {self._coins}"


class HasCard(State):
    def insert(self, coin: int) -> str:
        return f"Coin back: {coin}"

    def tap(self) -> str:
        return "Card is already ready"

    def choose(self, snack: str) -> str:
        if not self._machine.has(snack):
            return "Sold out"
        if not self._machine.charge_card(self._machine.price(snack)):
            return "Card refused"
        self._machine.state = Ready(self._machine)
        return self._machine.drop(snack) + ", paid by card"

    def cancel(self) -> str:
        self._machine.state = Ready(self._machine)
        return "Card released"
