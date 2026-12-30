"""Say why, add the UK, stop suspended drivers: the obvious way."""

from datetime import date

from hr_system import HrSystem
from step4_simple import Document, Driver


def why_not(driver: Driver, day: date) -> list[str]:
    reasons = []
    if HrSystem().fetch_status(driver.driver_id) == "SUSPENDED":
        reasons.append("suspended")
    if driver.country == "India":
        if not driver.has_valid(Document.LICENCE, day):
            reasons.append("no valid driving licence")
        if not driver.has_valid(Document.BACKGROUND, day):
            reasons.append("no valid background check")
        if driver.age_on(day) < 20:
            reasons.append("under 20")
    if driver.country == "Germany":
        if not driver.has_valid(Document.LICENCE, day):
            reasons.append("no valid driving licence")
        if not driver.has_valid(Document.SAFETY, day):
            reasons.append("no valid safety training")
        if driver.age_on(day) < 18:
            reasons.append("under 18")
    if driver.country == "UK":
        if not driver.has_valid(Document.LICENCE, day):
            reasons.append("no valid driving licence")
        if not driver.has_valid(Document.BACKGROUND, day):
            reasons.append("no valid background check")
        if not driver.has_valid(Document.SAFETY, day):
            reasons.append("no valid safety training")
        if driver.age_on(day) < 21:
            reasons.append("under 21")
    return reasons
