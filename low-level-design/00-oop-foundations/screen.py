"""The screen turns any player error into a sentence."""

from errors import PlayerError


def skip_button(player, seconds: int) -> None:
    try:
        print("Now at", player.skip_forward(seconds))
    except PlayerError as error:
        print("Sorry:", error)
