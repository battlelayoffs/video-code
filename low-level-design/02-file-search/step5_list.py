"""Change 2, the easy fix: extension becomes a list, so the OR hides inside one if."""

from step4_simple import File, Folder


def search(
    folder: Folder,
    extensions: list[str] | None = None,
    larger_than: int | None = None,
    name_contains: str | None = None,
) -> list[File]:
    found = []
    for item in folder.items:
        if isinstance(item, Folder):
            found += search(item, extensions, larger_than, name_contains)
            continue
        if extensions is not None and not any(item.name.lower().endswith("." + e.lower()) for e in extensions):
            continue
        if larger_than is not None and item.size <= larger_than:
            continue
        if name_contains is not None and name_contains.lower() not in item.name.lower():
            continue
        found.append(item)
    return found
