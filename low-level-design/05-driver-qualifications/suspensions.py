"""The final HR plug: a word we don't know is an error, and never a yes."""

from hr_system import HrSystem
from rules import Suspensions


class HrSuspensions(Suspensions):
    def __init__(self, hr: HrSystem) -> None:
        self._hr = hr

    def is_suspended(self, driver_id: str) -> bool:
        status = self._hr.fetch_status(driver_id)
        if status not in ("ACTIVE", "SUSPENDED"):
            raise ValueError(f"HR sent a word we don't know: {status}")
        return status == "SUSPENDED"
