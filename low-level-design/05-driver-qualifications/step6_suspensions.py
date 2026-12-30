"""The first plugs. The HR one has a gap, which step 7 closes."""

from hr_system import HrSystem
from rules import Suspensions


class SuspendedSet(Suspensions):
    def __init__(self, driver_ids: set[str]) -> None:
        self._driver_ids = driver_ids

    def is_suspended(self, driver_id: str) -> bool:
        return driver_id in self._driver_ids


class HrSuspensions(Suspensions):
    def __init__(self, hr: HrSystem) -> None:
        self._hr = hr

    def is_suspended(self, driver_id: str) -> bool:
        return self._hr.fetch_status(driver_id) == "SUSPENDED"
