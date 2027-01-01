"""Stand-ins for other companies' services. They only print."""


class SmsService:
    def send(self, phone: str, text: str) -> None:
        print(f"  SMS to {phone}: {text}")


class SmsServiceDown(SmsService):
    def send(self, phone: str, text: str) -> None:
        raise ConnectionError("SMS service: no answer")


class WhatsAppLibrary:
    """Somebody else's code. It wants one dictionary."""

    def push(self, message: dict[str, str]) -> None:
        print(f"  WhatsApp to {message['to']}: {message['body']}")


class EmailService:
    def send(self, address: str, subject: str, body: str) -> None:
        print(f"  Email to {address}: {subject}")
