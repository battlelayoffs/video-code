"""The same class, with Python writing __init__ for us."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Song:
    title: str
    seconds: int
