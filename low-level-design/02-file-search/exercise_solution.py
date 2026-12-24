"""Your turn: a file is suspicious if at least 2 of 3 rules match, without editing any existing class.

You can also do it with no new class, by listing every pair:
    OrFilter(AndFilter(a, b), AndFilter(a, c), AndFilter(b, c))
That's fine for 3 rules, which make 3 pairs. But 10 rules make 45 pairs, and "at least 3 of 10"
makes 120 groups. AtLeastFilter stays one line, and the number is easy to change.
"""

from file_search import File, Filter


class AtLeastFilter(Filter):
    def __init__(self, needed: int, *filters: Filter) -> None:
        if not 1 <= needed <= len(filters):
            raise ValueError("needed must be between 1 and the number of filters")
        self._needed = needed
        self._filters = filters

    def matches(self, file: File) -> bool:
        return sum(f.matches(file) for f in self._filters) >= self._needed
