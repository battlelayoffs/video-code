"""A player with one method: check, change, return."""

from step1_dataclass import Song


class Player:
    def __init__(self, song: Song) -> None:
        self.song = song
        self.position = 0
        self.volume = 50

    def skip_forward(self, seconds: int) -> int:
        if seconds <= 0:
            raise ValueError("Skip more than zero seconds")
        self.position = min(self.position + seconds, self.song.seconds)
        return self.position
