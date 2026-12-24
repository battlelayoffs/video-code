"""The simple version: two optional rules, no patterns."""

# What we agreed before writing any class:
# 1. Look inside sub-folders too, at every level.
# 2. "Bigger than" is strict: exactly 10 MB doesn't count.
# 3. Capital letters don't matter: .PDF is the same as .pdf.
# 4. Only files are results. Nothing found: an empty list, not an error.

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


def search(folder: Folder, extension: str | None = None, larger_than: int | None = None) -> list[File]:
    found = []
    for item in folder.items:
        if isinstance(item, Folder):
            found += search(item, extension, larger_than)
            continue
        if extension is not None and not item.name.lower().endswith("." + extension.lower()):
            continue
        if larger_than is not None and item.size <= larger_than:
            continue
        found.append(item)
    return found
