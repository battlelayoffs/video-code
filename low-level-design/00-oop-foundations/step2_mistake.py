"""The honest mistake: position without self. It stops on the first skip."""

from step1_dataclass import Song


class Player:
    def __init__(self, song: Song) -> None:
        self.song = song
        self.position = 0
        self.volume = 50

    def skip_forward(self, seconds: int) -> int:
        if seconds <= 0:
            raise ValueError("Skip more than zero seconds")
        position = min(position + seconds, self.song.seconds)
        return position
