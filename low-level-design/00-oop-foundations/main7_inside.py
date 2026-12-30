"""It plays, but only a person can check it."""

from step7_inside import Player, Song

player = Player()
player.add(Song("Song A", 95))
player.press_play()
