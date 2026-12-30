"""Step 4: the callers. The station says what; a screen picks the words."""

from step4_simple import (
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
    except LockerError as problem:
        return f"Call support: {problem}"
    return f"Door open. Take {parcel.parcel_id}."
