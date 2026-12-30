"""Stands in for a real speaker: it prints instead of making sound."""


class Speaker:
    def play(self, title: str, position: int) -> None:
        print(f"Playing {title} from {position}")

    def stop(self) -> None:
        print("Silence")
