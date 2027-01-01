"""How much memory: a list of all visits, or one visit at a time?"""

import tracemalloc
from collections.abc import Iterator

from steps import count, read_visits


def many_lines(how_many: int) -> Iterator[str]:
    for n in range(how_many):
        yield f"2027-01-11T09:00,C{n % 500},page{n % 40}"


def peak(work) -> int:
    tracemalloc.start()
    work()
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return most


if __name__ == "__main__":
    n = 200_000
    whole = peak(lambda: count(list(read_visits(many_lines(n)))))
    single = peak(lambda: count(read_visits(many_lines(n))))
    print(f"As a list:   {whole / 1_000_000:.1f} MB")
    print(f"One by one:  {single / 1_000:.1f} KB")
