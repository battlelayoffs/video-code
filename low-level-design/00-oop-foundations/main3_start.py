"""Every player begins as stopped."""

from step3_player import Player, Song

player = Player(Song("Song A", 95))
print(player.state)
