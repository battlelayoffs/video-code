"""One button, pressed three times."""

from step3_player import Player, Song

player = Player(Song("Song A", 95))
for press in range(3):
    player.press_play()
    print(player.state)
