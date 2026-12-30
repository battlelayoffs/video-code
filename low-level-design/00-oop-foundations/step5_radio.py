"""A radio as a child of the player. It inherits a button it can't keep."""

from step4_player import Player, Song


class RadioPlayer(Player):
    def __init__(self, station: str) -> None:
        super().__init__()
        self.add(Song(station, 86_400))
