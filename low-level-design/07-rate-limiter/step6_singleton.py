"""One object for the whole program, enforced by the class itself."""

from step6_lock import LockedLimiter


class TheLimiter:
    _only: LockedLimiter | None = None

    @classmethod
    def get(cls, limit: int) -> LockedLimiter:
        if cls._only is None:
            cls._only = LockedLimiter(limit)
        return cls._only
