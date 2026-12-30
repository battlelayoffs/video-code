"""Step 5: a first try of the three-day rule, just after storing a parcel."""

from step4_simple import Parcel, Size
from step5_returns import Locker, LockerStation

if __name__ == "__main__":
    station = LockerStation([Locker("M1", Size.MEDIUM)])
    station.deposit(Parcel("P1", Size.MEDIUM))
    print("Sent back:", len(station.return_expired()))
