"""The final design, running: build the folders, build the filter, search. Run: python main.py"""

from file_search import MB, File, FilterBuilder, Folder, search


def main() -> None:
    drafts = Folder("drafts", [File("plan-draft.docx", 20 * MB)])
    work = Folder("work", [File("invoice.pdf", 2 * MB), File("contract.docx", 15 * MB), drafts])
    media = Folder("media", [File("trip.mp4", 300 * MB), File("Scan.PDF", 18 * MB)])
    old = Folder("old", [])
    home = Folder("home", [File("report.pdf", 12 * MB), File("notes.txt", 1 * MB), work, media, old])

    big_documents = (
        FilterBuilder()
        .extension("pdf", "docx")
        .larger_than(10 * MB)
        .name_without("draft")
        .build()
    )
    print([file.name for file in search(home, big_documents)])


if __name__ == "__main__":
    main()
