"""Practice answer: throw out the key that was used least often."""

from policies import EvictionPolicy


class LeastOften(EvictionPolicy):
    def __init__(self) -> None:
        self._uses: dict[str, int] = {}

    def added(self, key: str) -> None:
        self._uses[key] = 1

    def used(self, key: str) -> None:
        self._uses[key] += 1

    def removed(self, key: str) -> None:
        del self._uses[key]

    def victim(self) -> str:
        # If two keys are equal, min() keeps the one that was added first.
        # It looks at every key, so it gets slower as the cache grows.
        return min(self._uses, key=self._uses.__getitem__)
