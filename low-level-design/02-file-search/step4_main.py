"""The simple version, running: build the folders from the inside out, then search. Run: python step4_main.py"""

from step4_simple import MB, File, Folder, search


def main() -> None:
    drafts = Folder("drafts", [File("plan-draft.docx", 20 * MB)])
    work = Folder("work", [File("invoice.pdf", 2 * MB), File("contract.docx", 15 * MB), drafts])
    media = Folder("media", [File("trip.mp4", 300 * MB), File("Scan.PDF", 18 * MB)])
    old = Folder("old", [])
    home = Folder("home", [File("report.pdf", 12 * MB), File("notes.txt", 1 * MB), work, media, old])

    found = search(home, extension="pdf", larger_than=10 * MB)
    print([file.name for file in found])


if __name__ == "__main__":
    main()
