"""The viewer's class, handed to the player. No old class is edited."""

from exercise_solution import PlayCounter
from fake_speaker import FakeSpeaker
from player import Player, Song

counter = PlayCounter()
player = Player(FakeSpeaker())
player.on_change(counter.hear)
player.add(Song("Song A", 95))
player.add(Song("Song B", 200))
player.next_item()
player.next_item()
print(counter.count("Song A"), counter.count("Song B"), counter.count("Song Z"))
