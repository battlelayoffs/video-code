"""Anybody can set the volume to anything."""

from step2_player import Player, Song

player = Player(Song("Song A", 95))
player.volume = 900
print("Volume:", player.volume)
