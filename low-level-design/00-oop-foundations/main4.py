"""Empty queue, then a song."""

from screen import skip_button
from step4_player import Player, Song

player = Player()
skip_button(player, 30)
player.add(Song("Song A", 95))
skip_button(player, 30)
