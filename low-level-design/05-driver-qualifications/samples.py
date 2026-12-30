"""The drivers used in the video. Made up, like the rules."""

from datetime import date

from step4_simple import Document, Driver

TODAY = date(2027, 1, 11)

LATER = date(2028, 6, 30)
GOOD = Driver(
    "D1", "India", date(1995, 5, 1),
    {Document.LICENCE: LATER, Document.BACKGROUND: LATER},
)
# Two problems at once: the licence ran out yesterday, no safety training.
TWO_PROBLEMS = Driver(
    "D2", "Germany", date(2000, 3, 9),
    {Document.LICENCE: date(2027, 1, 10)},
)
# Every document, and 19 years old.
NINETEEN = Driver(
    "D3", "UK", date(2007, 6, 1),
    {document: LATER for document in Document},
)
# The hook: 12 years old, no documents, a country nobody wrote rules for.
TWELVE = Driver("D4", "France", date(2014, 8, 20), {})
