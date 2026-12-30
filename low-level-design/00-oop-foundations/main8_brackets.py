"""With brackets, Python runs the rule now, with nothing to work on."""

from fake_speaker import FakeSpeaker
from player import Player, repeat_one

player = Player(FakeSpeaker(), repeat_one())
