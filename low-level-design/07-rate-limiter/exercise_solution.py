"""Practice answer: a limit for the whole site, on top of each user's."""

from rate_limiter import RateLimiter, TieredLimiter


class SiteLimiter:
    def __init__(
        self, each_user: RateLimiter | TieredLimiter, everyone: RateLimiter
    ) -> None:
        self._each_user = each_user
        self._everyone = everyone

    def allow(self, user: str) -> bool:
        # The user first, so one noisy user can't use up the site's limit.
        # The cost: if the site is full, the user's own count still goes up.
        return self._each_user.allow(user) and self._everyone.allow("all")
