"""Practice answer: seats next to each other, so nobody sits alone."""

from show import Show


def seats_together(show: Show, row: list[str], how_many: int) -> list[str]:
    if how_many < 1:
        raise ValueError("Ask for at least one seat")
    together: list[str] = []
    for seat in row:
        if show.owner(seat) is None:
            together.append(seat)
            if len(together) == how_many:
                return together
        else:
            together = []  # someone sits here, so start again
    return []
