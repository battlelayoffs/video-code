"""Practice answer: report progress, and change nothing on the way."""

from collections.abc import Callable, Iterable, Iterator

from steps import Visit


class WithProgress:
    def __init__(
        self, visits: Iterable[Visit], every: int,
        tell: Callable[[str], None] = print,
    ) -> None:
        if every < 1:
            raise ValueError("Report after at least one visit")
        self._visits = visits
        self._every = every
        self._tell = tell

    def __iter__(self) -> Iterator[Visit]:
        for number, visit in enumerate(self._visits, start=1):
            if number % self._every == 0:
                self._tell(f"{number} visits so far")
            yield visit
