"""Step 6: the three-day test, without the three days."""

from fake_clock import FakeClock
from step4_simple import Parcel, Size
from step6_clock import Locker, LockerStation

if __name__ == "__main__":
    clock = FakeClock()
    m1 = Locker("M1", Size.MEDIUM)
    station = LockerStation([m1], clock)
    station.deposit(Parcel("P1", Size.MEDIUM))
    clock.forward(days=4)
    print("Sent back:", len(station.return_expired()))
    print("M1 is free:", m1.is_free)
