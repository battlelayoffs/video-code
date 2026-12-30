"""The simple version: two countries, one function, yes or no."""

from dataclasses import dataclass
from datetime import date
from enum import Enum


class Document(Enum):
    LICENCE = "driving licence"
    BACKGROUND = "background check"
    SAFETY = "safety training"


@dataclass(frozen=True)
class Driver:
    driver_id: str
    country: str
    born: date
    last_day: dict[Document, date]  # each document counts through this day

    def has_valid(self, document: Document, day: date) -> bool:
        last = self.last_day.get(document)
        return last is not None and day <= last

    def age_on(self, day: date) -> int:
        birthday = (self.born.month, self.born.day)
        still_to_come = (day.month, day.day) < birthday
        return day.year - self.born.year - still_to_come


def can_drive(driver: Driver, day: date) -> bool:
    if driver.country == "India":
        if not driver.has_valid(Document.LICENCE, day):
            return False
        if not driver.has_valid(Document.BACKGROUND, day):
            return False
        if driver.age_on(day) < 20:
            return False
    if driver.country == "Germany":
        if not driver.has_valid(Document.LICENCE, day):
            return False
        if not driver.has_valid(Document.SAFETY, day):
            return False
        if driver.age_on(day) < 18:
            return False
    return True
