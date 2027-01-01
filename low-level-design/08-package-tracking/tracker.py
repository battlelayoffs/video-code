"""The final tracker: one broken listener can't stop the others."""

import step6_tracker
from listeners import Listener, Moved


class Tracker(step6_tracker.Tracker):
    def __init__(self) -> None:
        super().__init__()
        self.missed: list[tuple[Listener, Moved]] = []

    def _tell(self, moved: Moved) -> None:
        for listener in self._listeners:
            try:
                listener.heard(moved)
            except Exception:
                self.missed.append((listener, moved))

    def try_again(self) -> None:
        missed, self.missed = self.missed, []
        for listener, moved in missed:
            try:
                listener.heard(moved)
            except Exception:
                self.missed.append((listener, moved))
