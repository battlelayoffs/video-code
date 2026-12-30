"""The player has a queue, and says so clearly when it is empty."""

from enum import Enum

from errors import NothingToPlayError
from step1_dataclass import Song


class State(Enum):
    STOPPED = "stopped"
    PLAYING = "playing"
    PAUSED = "paused"


class Player:
    def __init__(self) -> None:
        self._queue: list[Song] = []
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
    def now(self) -> Song | None:
        if len(self._queue) == 0:
            return None
        return self._queue[self._index]

    def add(self, song: Song) -> None:
        self._queue.append(song)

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

    def skip_forward(self, seconds: int) -> int:
        if seconds <= 0:
            raise ValueError("Skip more than zero seconds")
        song = self._current()
        self._position = min(self._position + seconds, song.seconds)
        return self._position

    def _current(self) -> Song:
        if self.now is None:
            raise NothingToPlayError("Add something to play first")
        return self.now
