"""Two listeners hear about the next song."""

from fake_speaker import FakeSpeaker
from listeners import headphones, lock_screen
from player import Player, Song

player = Player(FakeSpeaker())
player.add(Song("Song A", 95))
player.add(Song("Song B", 200))
player.on_change(lock_screen)
player.on_change(headphones)
player.next_item()
