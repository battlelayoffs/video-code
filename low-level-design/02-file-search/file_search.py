"""The final design: every rule is a filter, and a filter can hold other filters."""

# What we agreed before writing any class:
# 1. Look inside sub-folders too, at every level.
# 2. "Bigger than" is strict: exactly 10 MB doesn't count.
# 3. Capital letters don't matter: .PDF is the same as .pdf.
# 4. Only files are results. Nothing found: an empty list, not an error.

from abc import ABC, abstractmethod
from dataclasses import dataclass

MB = 1_000_000  # one megabyte, in bytes


@dataclass(frozen=True)
class File:
    name: str
    size: int  # in bytes


@dataclass(frozen=True)
class Folder:
    name: str
    items: list["File | Folder"]


class Filter(ABC):
    @abstractmethod
    def matches(self, file: File) -> bool:
        """True if this file should be in the results."""


class ExtensionFilter(Filter):
    def __init__(self, extension: str) -> None:
        self._ending = "." + extension.lower().lstrip(".")  # "pdf", ".pdf" and "PDF" all work

    def matches(self, file: File) -> bool:
        return file.name.lower().endswith(self._ending)


class LargerThanFilter(Filter):
    def __init__(self, size: int) -> None:
        self._size = size

    def matches(self, file: File) -> bool:
        return file.size > self._size


class NameContainsFilter(Filter):
    def __init__(self, text: str) -> None:
        self._text = text.lower()

    def matches(self, file: File) -> bool:
        return self._text in file.name.lower()


class AndFilter(Filter):
    def __init__(self, *filters: Filter) -> None:
        if not filters:
            raise ValueError("AndFilter needs at least one filter")
        self._filters = filters

    def matches(self, file: File) -> bool:
        return all(f.matches(file) for f in self._filters)


class OrFilter(Filter):
    def __init__(self, *filters: Filter) -> None:
        if not filters:
            raise ValueError("OrFilter needs at least one filter")
        self._filters = filters

    def matches(self, file: File) -> bool:
        return any(f.matches(file) for f in self._filters)


class NotFilter(Filter):
    def __init__(self, inner: Filter) -> None:
        self._inner = inner

    def matches(self, file: File) -> bool:
        return not self._inner.matches(file)


class FilterBuilder:
    """Collects rules one at a time. build() joins them with AND."""

    def __init__(self) -> None:
        self._filters: list[Filter] = []

    def extension(self, *extensions: str) -> "FilterBuilder":
        self._filters.append(OrFilter(*[ExtensionFilter(e) for e in extensions]))
        return self

    def larger_than(self, size: int) -> "FilterBuilder":
        self._filters.append(LargerThanFilter(size))
        return self

    def name_without(self, text: str) -> "FilterBuilder":
        self._filters.append(NotFilter(NameContainsFilter(text)))
        return self

    def build(self) -> Filter:
        return AndFilter(*self._filters)  # no rules at all: AndFilter raises


def search(folder: Folder, file_filter: Filter) -> list[File]:
    found = []
    to_visit: list[File | Folder] = [folder]  # our own to-do list, so very deep folders can't crash us
    while to_visit:
        item = to_visit.pop()
        if isinstance(item, Folder):
            to_visit.extend(reversed(item.items))  # reversed, so results keep the folder's order
        elif file_filter.matches(item):
            found.append(item)
    return found
