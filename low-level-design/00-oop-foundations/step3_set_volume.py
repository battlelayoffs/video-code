"""The volume gets a door: set_volume. The field itself is still open."""

from step1_dataclass import Song


class Player:
    def __init__(self, song: Song) -> None:
        self.song = song
        self.position = 0
        self.volume = 50

    def set_volume(self, level: int) -> None:
        if level < 0 or level > 100:
            raise ValueError("Volume goes from 0 to 100")
        self.volume = level

    def skip_forward(self, seconds: int) -> int:
        if seconds <= 0:
            raise ValueError("Skip more than zero seconds")
        self.position = min(self.position + seconds, self.song.seconds)
        return self.position
