"""The final player: a rule for what comes next, and listeners."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum

from errors import NothingToPlayError, PlayerError
from speaker import Speaker


class CannotSkipError(PlayerError):
    """It is live, so there is nothing to skip to."""


class Playable(ABC):
    title: str

    @abstractmethod
    def land_at(self, position: int, seconds: int) -> int:
        """Give the new position, or raise CannotSkipError."""


@dataclass(frozen=True)
class Song(Playable):
    title: str
    seconds: int

    def land_at(self, position: int, seconds: int) -> int:
        return min(position + seconds, self.seconds)


@dataclass(frozen=True)
class LiveRadio(Playable):
    title: str

    def land_at(self, position: int, seconds: int) -> int:
        raise CannotSkipError(f"{self.title} is live")


class State(Enum):
    STOPPED = "stopped"
    PLAYING = "playing"
    PAUSED = "paused"


def in_order(index: int, count: int) -> int:
    if index + 1 < count:
        return index + 1
    return 0


def repeat_one(index: int, count: int) -> int:
    return index


class Player:
    def __init__(self, speaker: Speaker, next_rule=in_order) -> None:
        self._speaker = speaker
        self._next_rule = next_rule
        self._listeners = []
        self._queue: list[Playable] = []
        self._index = 0
        self._position = 0
        self._volume = 50
        self._state = State.STOPPED

    @property
    def volume(self) -> int:
        return self._volume

    @property
    def state(self) -> State:
        return self._state

    @property
    def now(self) -> Playable | None:
        if len(self._queue) == 0:
            return None
        return self._queue[self._index]

    def add(self, item: Playable) -> None:
        self._queue.append(item)

    def set_volume(self, level: int) -> None:
        if level < 0 or level > 100:
            raise ValueError("Volume goes from 0 to 100")
        self._volume = level

    def press_play(self) -> None:
        self._current()  # stops here if the queue is empty
        if self._state == State.PLAYING:
            self._state = State.PAUSED
        else:
            self._state = State.PLAYING
        self._update_speaker()

    def skip_forward(self, seconds: int) -> int:
        if seconds <= 0:
            raise ValueError("Skip more than zero seconds")
        item = self._current()
        self._position = item.land_at(self._position, seconds)
        self._update_speaker()
        return self._position

    def next_item(self) -> None:
        self._current()  # stops here if the queue is empty
        self._index = self._next_rule(self._index, len(self._queue))
        self._position = 0
        self._update_speaker()
        self._announce()

    def on_change(self, listener) -> None:
        self._listeners.append(listener)

    def _current(self) -> Playable:
        if self.now is None:
            raise NothingToPlayError("Add something to play first")
        return self.now

    def _update_speaker(self) -> None:
        if self._state == State.PLAYING:
            self._speaker.play(self._current().title, self._position)
        else:
            self._speaker.stop()

    def _announce(self) -> None:
        for listener in self._listeners:
            listener(self._current().title)
