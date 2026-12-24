"""The folder every example searches: 7 files. Each step passes in its own File and Folder classes."""

MB = 1_000_000


def home(m):
    return m.Folder("home", [
        m.File("report.pdf", 12 * MB),
        m.File("notes.txt", 1 * MB),
        m.Folder("work", [
            m.File("invoice.pdf", 2 * MB),
            m.File("contract.docx", 15 * MB),
            m.Folder("drafts", [m.File("plan-draft.docx", 20 * MB)]),
        ]),
        m.Folder("media", [m.File("trip.mp4", 300 * MB), m.File("Scan.PDF", 18 * MB)]),
        m.Folder("old", []),
    ])
