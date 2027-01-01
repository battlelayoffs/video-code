from datetime import datetime


def at(text: str) -> datetime:
    """at("10:30") is half past ten on the day we use in the video."""
    hour, minute = map(int, text.split(":"))
    return datetime(2027, 1, 11, hour, minute)
