"""Step 4: create the lockers and the station, then use them."""

from step4_screens import customer_screen, driver_screen
from step4_simple import Locker, LockerStation, Parcel, Size

if __name__ == "__main__":
    station = LockerStation([
        Locker("L1", Size.LARGE),
        Locker("S1", Size.SMALL),
        Locker("M1", Size.MEDIUM),
    ])
    code = station.deposit(Parcel("P1", Size.MEDIUM))
    print(driver_screen(station, Parcel("P2", Size.SMALL)))
    print(driver_screen(station, Parcel("P3", Size.SMALL)))
    print(driver_screen(station, Parcel("P4", Size.MEDIUM)))
    print(customer_screen(station, code))
    print(customer_screen(station, code))
