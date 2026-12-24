"""Change 1, search by name: one more option, one more if, and every call passes it on."""

from step4_simple import File, Folder


def search(
    folder: Folder,
    extension: str | None = None,
    larger_than: int | None = None,
    name_contains: str | None = None,
) -> list[File]:
    found = []
    for item in folder.items:
        if isinstance(item, Folder):
            found += search(item, extension, larger_than, name_contains)
            continue
        if extension is not None and not item.name.lower().endswith("." + extension.lower()):
            continue
        if larger_than is not None and item.size <= larger_than:
            continue
        if name_contains is not None and name_contains.lower() not in item.name.lower():
            continue
        found.append(item)
    return found
