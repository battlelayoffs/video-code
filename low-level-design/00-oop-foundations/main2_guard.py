"""The guard, tried before the rest."""

from step2_player import Player, Song

player = Player(Song("Song A", 95))
player.skip_forward(0)
