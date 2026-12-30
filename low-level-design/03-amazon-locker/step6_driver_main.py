"""Step 6, after the second fix: the same story, told correctly."""

from fake_clock import FakeClock
from step4_simple import Parcel, Size
from step6_driver import ExpiredCodeError, Locker, LockerStation

if __name__ == "__main__":
    clock = FakeClock()
    m1 = Locker("M1", Size.MEDIUM)
    station = LockerStation([m1], clock)
    code = station.deposit(Parcel("P1", Size.MEDIUM))
    clock.forward(days=4)
    try:
        station.pick_up(code)
    except ExpiredCodeError:
        print("Too late. This parcel is going back.")
    print("M1 is free:", m1.is_free)
    print("Driver takes:", station.take_next_expired().parcel_id)
    print("M1 is free:", m1.is_free)
