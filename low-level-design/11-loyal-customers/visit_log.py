"""The final version: something you can walk through again and again."""

from collections.abc import Callable, Iterable, Iterator

from steps import Visit, parse


class VisitLog:
    def __init__(self, open_lines: Callable[[], Iterable[str]]) -> None:
        self._open_lines = open_lines
        self.bad_lines = 0

    def __iter__(self) -> Iterator[Visit]:
        self.bad_lines = 0
        for line in self._open_lines():  # opened again for every walk
            visit = parse(line)
            if visit is None:
                self.bad_lines += 1
            else:
                yield visit


class Without:
    def __init__(
        self, visits: Iterable[Visit], unwanted: Callable[[Visit], bool]
    ) -> None:
        self._visits = visits
        self._unwanted = unwanted

    def __iter__(self) -> Iterator[Visit]:
        return (v for v in self._visits if not self._unwanted(v))


def lines_of(paths: list[str]) -> Iterator[str]:
    for path in paths:
        with open(path, encoding="utf-8") as file:
            yield from file  # one line at a time
