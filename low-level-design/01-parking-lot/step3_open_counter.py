"""Step 3, the mistake: anyone can change the count, so the lot can end up lying."""


class OpenLot:
    def __init__(self, free: int) -> None:
        self.free = free


def entry_gate(lot: OpenLot) -> None:
    lot.free -= 1


def exit_gate(lot: OpenLot) -> None:
    print("Goodbye!")  # forgot to add the spot back
