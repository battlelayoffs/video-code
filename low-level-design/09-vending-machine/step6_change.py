"""Change from a chain of coin tubes. It has a bug (step 7)."""


class CoinTube:
    def __init__(self, value: int, next_tube: "CoinTube | None") -> None:
        self._value = value
        self._next = next_tube

    def give(self, amount: int, box: dict[int, int]) -> list[int] | None:
        """The coins for this amount, or None if it can't be done."""
        most = min(amount // self._value, box.get(self._value, 0))
        mine = [self._value] * most
        rest = amount - sum(mine)
        if rest == 0:
            return mine
        if self._next is None:
            return None
        others = self._next.give(rest, box)
        return None if others is None else mine + others
