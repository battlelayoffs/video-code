"""The rules, as a table. Made up for this video: not legal advice."""

from rules import HasValid, MinimumAge, NotSuspended, Rule, Suspensions
from step4_simple import Document

LICENCE = HasValid(Document.LICENCE)
BACKGROUND = HasValid(Document.BACKGROUND)
SAFETY = HasValid(Document.SAFETY)


def country_rules(suspensions: Suspensions) -> dict[str, list[Rule]]:
    active = NotSuspended(suspensions)
    return {
        "India": [active, LICENCE, BACKGROUND, MinimumAge(20)],
        "Germany": [active, LICENCE, SAFETY, MinimumAge(18)],
        "UK": [active, LICENCE, BACKGROUND, SAFETY, MinimumAge(21)],
    }
