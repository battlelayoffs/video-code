"""A silent test of play and pause."""

from fake_speaker import FakeSpeaker
from step7_player import Player, Song

speaker = FakeSpeaker()
player = Player(speaker)
player.add(Song("Song A", 95))
player.press_play()
player.press_play()
print(speaker.heard)
assert speaker.heard == ["Song A", "stop"]
