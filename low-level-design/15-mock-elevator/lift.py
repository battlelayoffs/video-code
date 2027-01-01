"""The final lift: finish one direction before you turn around."""

from step4_simple import NearestLift


class Lift(NearestLift):
    def __init__(self, floor: int = 0) -> None:
        super().__init__(floor)
        self._going_up = True

    def _target(self) -> int:
        above = [s for s in self.stops if s > self.floor]
        below = [s for s in self.stops if s < self.floor]
        if self._going_up and not above:
            self._going_up = False
        elif not self._going_up and not below:
            self._going_up = True
        return min(above) if self._going_up else max(below)
