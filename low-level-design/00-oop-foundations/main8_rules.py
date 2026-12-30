"""One player class, two rules."""

from player import Player, Song, repeat_one
from speaker import Speaker

for player in [Player(Speaker()), Player(Speaker(), repeat_one)]:
    player.add(Song("Song A", 95))
    player.add(Song("Song B", 200))
    player.press_play()
    player.next_item()
