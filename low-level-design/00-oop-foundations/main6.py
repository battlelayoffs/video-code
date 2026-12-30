"""The same button on a song and on live radio."""

from screen import skip_button
from step6_player import LiveRadio, Player, Song

for item in [Song("Song A", 95), LiveRadio("Radio X")]:
    player = Player()
    player.add(item)
    skip_button(player, 30)
