from fake_clock import FakeClock
from step4_simple import SimpleLimiter

if __name__ == "__main__":
    clock = FakeClock()
    limiter = SimpleLimiter(limit=3, clock=clock)
    print("First minute:", [limiter.allow("U1") for _ in range(4)])
    print("Someone else:", limiter.allow("U2"))
    clock.now = 60
    print("Next minute: ", limiter.allow("U1"))
