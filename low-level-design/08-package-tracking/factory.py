"""From a name in a settings file to a listener that is ready to use."""

from collections.abc import Callable

from listeners import (
    ByEmail, ByText, Listener, Log, SmsAdapter, WhatsAppAdapter,
)
from senders import EmailService, SmsService, WhatsAppLibrary

MAKERS: dict[str, Callable[[], Listener]] = {
    "sms": lambda: ByText(SmsAdapter(SmsService())),
    "whatsapp": lambda: ByText(WhatsAppAdapter(WhatsAppLibrary())),
    "email": lambda: ByEmail(EmailService()),
    "log": Log,
}


def make_listener(name: str) -> Listener:
    if name not in MAKERS:
        raise ValueError(f"Unknown channel: {name}")
    return MAKERS[name]()
