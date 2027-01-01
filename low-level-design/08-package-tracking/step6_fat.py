"""One big interface. The log has to pretend."""

from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def send_text(self, phone: str, text: str) -> None: ...

    @abstractmethod
    def send_email(self, address: str, subject: str, body: str) -> None: ...

    @abstractmethod
    def write_log(self, line: str) -> None: ...


class LogChannel(Channel):
    def __init__(self) -> None:
        self.lines: list[str] = []

    def send_text(self, phone: str, text: str) -> None:
        raise NotImplementedError("A log can't send a text")

    def send_email(self, address: str, subject: str, body: str) -> None:
        raise NotImplementedError("A log can't send an email")

    def write_log(self, line: str) -> None:
        self.lines.append(line)
