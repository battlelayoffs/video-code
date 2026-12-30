"""One parcel's story in the final version: stored, missed, returned."""

from fake_clock import FakeClock
from locker_station import Locker, LockerStation, Parcel, Size
from screens import customer_screen, driver_screen

if __name__ == "__main__":
    clock = FakeClock()
    m1 = Locker("M1", Size.MEDIUM)
    station = LockerStation([m1], clock, new_code=lambda: "042917")
    print(driver_screen(station, Parcel("P1", Size.MEDIUM)))
    clock.forward(days=4)
    print(customer_screen(station, "042917"))
    print("M1 is free:", m1.is_free)
    print("Driver takes:", station.take_next_expired().parcel_id)
    print("M1 is free:", m1.is_free)
