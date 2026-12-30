"""The obvious way to add "repeat one": a mode, checked with an if."""


def next_index(mode: str, index: int, count: int) -> int:
    if mode == "repeat one":
        return index
    if index + 1 < count:
        return index + 1
    return 0


print("Next:", next_index("repeat-one", 0, 3))
