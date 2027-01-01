"""Everyone who wants to know that a parcel has moved."""

from abc import ABC, abstractmethod
from dataclasses import dataclass

from senders import EmailService, SmsService, WhatsAppLibrary
from step4_simple import Status


@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    phone: str
    email: str


@dataclass(frozen=True)
class Moved:
    parcel: Parcel
    old: Status
    new: Status

    @property
    def text(self) -> str:
        return f"Your parcel is {self.new.value}"


class Listener(ABC):
    @abstractmethod
    def heard(self, moved: Moved) -> None: ...


class ByEmail(Listener):
    def __init__(self, service: EmailService) -> None:
        self._service = service

    def heard(self, moved: Moved) -> None:
        self._service.send(moved.parcel.email, moved.text, moved.text)


class Log(Listener):
    def __init__(self) -> None:
        self.lines: list[str] = []

    def heard(self, moved: Moved) -> None:
        self.lines.append(f"{moved.parcel.parcel_id}: {moved.new.value}")


class TextSender(ABC):
    """All we need from anyone who can send a short message."""

    @abstractmethod
    def send(self, phone: str, text: str) -> None: ...


class ByText(Listener):
    def __init__(self, sender: TextSender) -> None:
        self._sender = sender

    def heard(self, moved: Moved) -> None:
        self._sender.send(moved.parcel.phone, moved.text)


class SmsAdapter(TextSender):
    def __init__(self, service: SmsService) -> None:
        self._service = service

    def send(self, phone: str, text: str) -> None:
        self._service.send(phone, text)


class WhatsAppAdapter(TextSender):
    def __init__(self, library: WhatsAppLibrary) -> None:
        self._library = library

    def send(self, phone: str, text: str) -> None:
        self._library.push({"to": phone, "body": text})
