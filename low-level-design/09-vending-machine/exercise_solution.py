"""Practice answer: a key opens the machine, and every button says so."""

from machine import Machine
from states import Ready, State


class Service(State):
    def insert(self, coin: int) -> str:
        return f"Coin back: {coin}"

    def tap(self) -> str:
        return "Being refilled"

    def choose(self, snack: str) -> str:
        return "Being refilled"

    def cancel(self) -> str:
        return "Nothing to give back"


def open_with_key(machine: Machine) -> str:
    # The catch: somebody's money may still be inside.
    message = machine.cancel()
    machine.state = Service(machine)
    return message


def close_with_key(machine: Machine) -> None:
    machine.state = Ready(machine)
