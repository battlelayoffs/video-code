"""Skip four times through a 95-second song."""

from step2_player import Player, Song

player = Player(Song("Song A", 95))
for press in range(4):
    print(player.skip_forward(30))
