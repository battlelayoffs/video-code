from change import coin_chain
from machine import Machine


def build_machine() -> Machine:
    return Machine(
        prices={"chips": 12, "water": 20},
        stock={"chips": 2, "water": 1},
        box={5: 1, 2: 4},
        chain=coin_chain([20, 10, 5, 2, 1]),
        charge_card=lambda amount: True,  # in real life: the card reader
    )


if __name__ == "__main__":
    machine = build_machine()
    print(machine.tap())
    print(machine.insert(10))
    print(machine.choose("water"))
    print(machine.insert(20))
    print(machine.tap())
    print(machine.choose("chips"))
