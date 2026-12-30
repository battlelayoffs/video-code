"""The same press, on the version that forgot self."""

from step2_mistake import Player, Song

player = Player(Song("Song A", 95))
print(player.skip_forward(30))
