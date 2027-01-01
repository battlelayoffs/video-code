"""Practice answer: send the lift with the fewest stops."""

from choosers import Chooser
from step4_simple import NearestLift


class LeastBusy(Chooser):
    def choose(self, lifts: list[NearestLift], floor: int) -> NearestLift:
        # Fewest stops first. If two are equal, the closer one.
        return min(
            lifts, key=lambda lift: (len(lift.stops), abs(lift.floor - floor))
        )
