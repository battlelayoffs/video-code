"""A stretch of time that can't be wrong, because it checks itself."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class TimeSlot:
    start: datetime
    end: datetime

    def __post_init__(self) -> None:
        if self.end <= self.start:
            raise ValueError("A slot has to end after it starts")

    def overlaps(self, other: TimeSlot) -> bool:
        return self.start < other.end and other.start < self.end

    def wider(self, by: timedelta) -> TimeSlot:
        return TimeSlot(self.start - by, self.end + by)
