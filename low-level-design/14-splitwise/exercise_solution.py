"""Practice answer: pay for the nights you stayed."""

from splits import Split, SplitError


class ByNights(Split):
    def __init__(self, nights: dict[str, int]) -> None:
        self._nights = nights

    def check(self, total: int, people: list[str]) -> None:
        super().check(total, people)
        if set(people) != set(self._nights):
            raise SplitError("Give the nights for each person")
        if min(self._nights.values()) < 0 or not any(self._nights.values()):
            raise SplitError("Somebody has to stay at least one night")

    def part(self, person: str, total: int, people: list[str]) -> int:
        return total * self._nights[person] // sum(self._nights.values())
