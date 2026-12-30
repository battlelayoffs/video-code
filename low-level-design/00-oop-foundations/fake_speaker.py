"""A speaker for tests: it makes no sound, it writes a list."""


class FakeSpeaker:
    def __init__(self) -> None:
        self.heard = []

    def play(self, title: str, position: int) -> None:
        self.heard.append(title)

    def stop(self) -> None:
        self.heard.append("stop")
