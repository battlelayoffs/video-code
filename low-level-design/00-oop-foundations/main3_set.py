"""The door refuses 900."""

from step3_player import Player, Song

player = Player(Song("Song A", 95))
player.set_volume(900)
