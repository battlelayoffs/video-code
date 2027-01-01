"""Email, a log and WhatsApp, added the obvious way."""

from senders import EmailService, SmsService, WhatsAppLibrary
from step4_simple import NEXT, MoveError, Status


class BusyTracker:
    def __init__(self, sms: SmsService) -> None:
        self._sms = sms
        self._email = EmailService()
        self._whatsapp = WhatsAppLibrary()
        self._log: list[str] = []
        self._status = {"P1": Status.ORDERED}

    def move(self, parcel: str, new: Status) -> None:
        old = self._status[parcel]
        if new not in NEXT[old]:
            raise MoveError(f"{old.value} -> {new.value}")
        text = f"Your parcel is {new.value}"
        self._sms.send("555-0101", text)
        self._email.send("p1@example.com", text, text)
        self._whatsapp.push({"to": "555-0101", "body": text})
        self._log.append(f"{parcel}: {new.value}")
        self._status[parcel] = new
