"""Small steps. Each one takes things one by one, and passes them on."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True)
class Visit:
    day: str
    customer: str
    page: str


def parse(line: str) -> Visit | None:
    parts = line.strip().split(",")
    if len(parts) != 3 or not all(parts):
        return None
    time, customer, page = parts
    return Visit(time[:10], customer, page)


def read_visits(lines: Iterable[str]) -> Iterator[Visit]:
    for line in lines:
        visit = parse(line)
        if visit is not None:
            yield visit


def without_bots(visits: Iterable[Visit]) -> Iterator[Visit]:
    for visit in visits:
        if not visit.customer.startswith("bot"):
            yield visit


def count(visits: Iterable[Visit]) -> int:
    return sum(1 for _ in visits)


def loyal(
    visits: Iterable[Visit], min_days: int = 2, min_pages: int = 2
) -> list[str]:
    days: dict[str, set[str]] = {}
    pages: dict[str, set[str]] = {}
    for visit in visits:
        days.setdefault(visit.customer, set()).add(visit.day)
        pages.setdefault(visit.customer, set()).add(visit.page)
    return sorted(
        c for c in days
        if len(days[c]) >= min_days and len(pages[c]) >= min_pages
    )


def top_customers(visits: Iterable[Visit], how_many: int) -> list[str]:
    pages: dict[str, set[str]] = {}
    for visit in visits:
        pages.setdefault(visit.customer, set()).add(visit.page)
    return sorted(pages, key=lambda c: (-len(pages[c]), c))[:how_many]
