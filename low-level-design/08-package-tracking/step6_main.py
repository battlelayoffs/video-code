from factory import make_listener
from listeners import Parcel
from step4_simple import Status
from tracker import Tracker

SETTINGS = ["sms", "email", "whatsapp"]  # in real life: a settings file


def build_tracker() -> Tracker:
    tracker = Tracker()
    for name in SETTINGS:
        tracker.listen(make_listener(name))
    return tracker


if __name__ == "__main__":
    tracker = build_tracker()
    tracker.add(Parcel("P1", "555-0101", "p1@example.com"))
    for new in (Status.SHIPPED, Status.IN_VAN):
        print(new.value)
        tracker.move("P1", new)
