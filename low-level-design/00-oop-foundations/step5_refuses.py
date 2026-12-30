"""The quick fix: the child overrides skip, and refuses. Now the screen crashes."""

from screen import skip_button
from step5_radio import RadioPlayer


class LivePlayer(RadioPlayer):
    def skip_forward(self, seconds: int) -> int:
        raise NotImplementedError("Radio is live")


skip_button(LivePlayer("Radio X"), 30)
