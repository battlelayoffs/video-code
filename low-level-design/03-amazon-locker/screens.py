"""The callers. The station says what went wrong; a screen picks the words."""

from locker_station import (
    ExpiredCodeError,
    LockerError,
    LockerStation,
    NoLockerError,
    Parcel,
    WrongCodeError,
)


def driver_screen(station: LockerStation, parcel: Parcel) -> str:
    try:
        station.deposit(parcel)
    except NoLockerError:
        return "No locker fits. Try the next station."
    except LockerError as problem:
        return f"Call support: {problem}"
    return "Stored. The customer gets the code."


def customer_screen(station: LockerStation, code: str) -> str:
    try:
        parcel = station.pick_up(code)
    except WrongCodeError:
        return "Wrong code. Please try again."
    except ExpiredCodeError:
        return "Too late. This parcel is going back."
    except LockerError as problem:
        return f"Call support: {problem}"
    return f"Door open. Take {parcel.parcel_id}."
