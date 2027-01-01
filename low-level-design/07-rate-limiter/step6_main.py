from rate_limiter import RateLimiter, TieredLimiter

PREMIUM = {"U7"}  # in real life: a lookup in the user table


def tier_of(user: str) -> str:
    return "premium" if user in PREMIUM else "free"


def build_limiter() -> TieredLimiter:
    limiters = {"free": RateLimiter(10), "premium": RateLimiter(100)}
    return TieredLimiter(limiters, tier_of)


if __name__ == "__main__":
    limiter = build_limiter()  # made once, here, and handed to both
    website = limiter
    phone_app = limiter
    print("Free:   ", sum(website.allow("U1") for _ in range(8))
          + sum(phone_app.allow("U1") for _ in range(8)), "of 16")
    print("Premium:", sum(website.allow("U7") for _ in range(16)), "of 16")
