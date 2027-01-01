"""Somebody pressed a button. Which lift should go?"""

from abc import ABC, abstractmethod

from step4_simple import NearestLift


class Chooser(ABC):
    @abstractmethod
    def choose(self, lifts: list[NearestLift], floor: int) -> NearestLift: ...


class Closest(Chooser):
    def choose(self, lifts: list[NearestLift], floor: int) -> NearestLift:
        return min(lifts, key=lambda lift: abs(lift.floor - floor))
