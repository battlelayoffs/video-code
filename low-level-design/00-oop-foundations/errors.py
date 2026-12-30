"""Named errors: one parent, one child so far."""


class PlayerError(Exception):
    """Anything that can go wrong in the player."""


class NothingToPlayError(PlayerError):
    """The queue is empty."""
