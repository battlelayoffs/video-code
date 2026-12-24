"""Step 6, filters arrive: search takes one filter, and a filter can hold other filters.

Two things here change in step 7, and file_search.py has the final version of both:
AndFilter and OrFilter don't check for an empty group yet, and search still calls itself for each folder.
"""

from file_search import MB, ExtensionFilter, File, Filter, Folder, LargerThanFilter, NameContainsFilter, NotFilter


def search(folder: Folder, file_filter: Filter) -> list[File]:
    found = []
    for item in folder.items:
        if isinstance(item, Folder):
            found += search(item, file_filter)
        elif file_filter.matches(item):
            found.append(item)
    return found


class AndFilter(Filter):
    def __init__(self, *filters: Filter) -> None:
        self._filters = filters

    def matches(self, file: File) -> bool:
        return all(f.matches(file) for f in self._filters)


class OrFilter(Filter):
    def __init__(self, *filters: Filter) -> None:
        self._filters = filters

    def matches(self, file: File) -> bool:
        return any(f.matches(file) for f in self._filters)


# The two meanings of the hook's sentence, as trees.
everything_over_10 = AndFilter(OrFilter(ExtensionFilter("pdf"), ExtensionFilter("docx")), LargerThanFilter(10 * MB))
any_pdf_or_big_word = OrFilter(ExtensionFilter("pdf"), AndFilter(ExtensionFilter("docx"), LargerThanFilter(10 * MB)))

# The longer sentence, written by hand, before the builder.
big_documents_by_hand = AndFilter(
    OrFilter(ExtensionFilter("pdf"), ExtensionFilter("docx")),
    LargerThanFilter(10 * MB), NotFilter(NameContainsFilter("draft")))
