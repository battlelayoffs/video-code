"""The player guards its own state."""

from enum import Enum

from step1_dataclass import Song


class State(Enum):
    STOPPED = "stopped"
    PLAYING = "playing"
    PAUSED = "paused"


class Player:
    def __init__(self, song: Song) -> None:
        self._song = song
        self._position = 0
        self._volume = 50
        self._state = State.STOPPED

    @property
    def volume(self) -> int:
        return self._volume

    @property
    def state(self) -> State:
        return self._state

    def set_volume(self, level: int) -> None:
        if level < 0 or level > 100:
            raise ValueError("Volume goes from 0 to 100")
        self._volume = level

    def press_play(self) -> None:
        if self._state == State.PLAYING:
            self._state = State.PAUSED
        else:
            self._state = State.PLAYING

    def skip_forward(self, seconds: int) -> int:
        if seconds <= 0:
            raise ValueError("Skip more than zero seconds")
        self._position = min(self._position + seconds, self._song.seconds)
        return self._position
