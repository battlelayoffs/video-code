"""The volume can be read from outside, but not set."""

from step3_player import Player, Song

player = Player(Song("Song A", 95))
print("Volume:", player.volume)
player.volume = 900
