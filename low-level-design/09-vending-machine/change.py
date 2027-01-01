"""The final chain: a tube can give fewer coins if the rest gets stuck."""


class CoinTube:
    def __init__(self, value: int, next_tube: "CoinTube | None") -> None:
        self._value = value
        self._next = next_tube

    def give(self, amount: int, box: dict[int, int]) -> list[int] | None:
        """The coins for this amount, or None if it can't be done."""
        most = min(amount // self._value, box.get(self._value, 0))
        for count in range(most, -1, -1):  # most first, then fewer
            mine = [self._value] * count
            rest = amount - sum(mine)
            if rest == 0:
                return mine
            if self._next is not None:
                others = self._next.give(rest, box)
                if others is not None:
                    return mine + others
        return None


def coin_chain(values: list[int], tube: type = CoinTube) -> CoinTube:
    chain = None
    for value in sorted(values):  # the smallest coin ends up last
        chain = tube(value, chain)
    if chain is None:
        raise ValueError("A chain needs at least one kind of coin")
    return chain
