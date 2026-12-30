"""Volume and play work for free. So does skipping into the future."""

from step5_radio import RadioPlayer

radio = RadioPlayer("Radio X")
radio.press_play()
print(radio.state)
print("Now at", radio.skip_forward(30))
