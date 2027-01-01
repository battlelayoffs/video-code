"""The simple version: one lift that always goes to the nearest stop."""


class NearestLift:
    def __init__(self, floor: int = 0) -> None:
        self.floor = floor
        self.waiting: set[int] = set()  # people standing at a door
        self.inside: set[int] = set()  # buttons pressed in the lift

    @property
    def stops(self) -> set[int]:
        return self.waiting | self.inside

    def step(self) -> bool:
        """Move one floor, or open the doors. True if the doors opened."""
        if not self.stops:
            return False
        if self.floor in self.stops:
            self.waiting.discard(self.floor)
            self.inside.discard(self.floor)
            return True
        self.floor += 1 if self._target() > self.floor else -1
        return False

    def _target(self) -> int:
        return min(sorted(self.stops), key=lambda s: abs(s - self.floor))
