"""Stands in for another team's system. From a laptop, it can't be reached."""


class HrSystem:
    def fetch_status(self, driver_id: str) -> str:
        raise ConnectionError("HR system: no connection")
