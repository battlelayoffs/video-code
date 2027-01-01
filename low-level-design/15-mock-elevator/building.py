"""The building sends lifts. It never decides which one is best."""

from choosers import Chooser
from step4_simple import NearestLift


class NoLift(Exception):
    pass


class Building:
    def __init__(self, lifts: list[NearestLift], chooser: Chooser) -> None:
        self._lifts = list(lifts)
        self._chooser = chooser
        self._stuck: set[int] = set()  # calls that no lift can take yet

    def call(self, floor: int) -> NearestLift:
        if not self._lifts:
            self._stuck.add(floor)
            raise NoLift("Every lift is out of service")
        lift = self._chooser.choose(self._lifts, floor)
        lift.waiting.add(floor)
        return lift

    def take_out(self, lift: NearestLift) -> None:
        """This lift has broken down. Its callers still need one."""
        self._lifts.remove(lift)
        calls = sorted(lift.waiting)
        lift.waiting.clear()
        if not self._lifts:
            self._stuck.update(calls)
            return
        for floor in calls:
            self.call(floor)

    def bring_back(self, lift: NearestLift) -> None:
        self._lifts.append(lift)
        for floor in sorted(self._stuck):
            self.call(floor)
        self._stuck.clear()

    def step(self) -> None:
        for lift in self._lifts:
            lift.step()
