"""Change 3, what people try: a switch for "all the rules" or "any rule". It can't mix the two."""

from step4_simple import File, Folder


def search(folder: Folder, extensions: list[str], larger_than: int, match_any: bool) -> list[File]:
    found = []
    for item in folder.items:
        if isinstance(item, Folder):
            found += search(item, extensions, larger_than, match_any)
            continue
        right_kind = any(item.name.lower().endswith("." + e.lower()) for e in extensions)
        big_enough = item.size > larger_than
        if (right_kind or big_enough) if match_any else (right_kind and big_enough):
            found.append(item)
    return found
