"""The SMS service is down. What does our system believe?"""

import step6_tracker
import tracker
from listeners import ByText, Log, Parcel, SmsAdapter
from senders import SmsServiceDown
from step4_simple import SimpleTracker, Status

TO_THE_DOOR = (Status.SHIPPED, Status.IN_VAN, Status.DELIVERED)

if __name__ == "__main__":
    simple = SimpleTracker(lambda parcel, text: None)
    simple.add("P1")
    simple.move("P1", Status.SHIPPED)
    simple.move("P1", Status.IN_VAN)
    simple._send_sms = SmsServiceDown().send  # the service goes down here
    try:
        simple.move("P1", Status.DELIVERED)
    except ConnectionError as error:
        print("Error:", error)
    print("Our system says:", simple.status("P1").value)

    for module in (step6_tracker, tracker):
        one, log = module.Tracker(), Log()
        one.add(Parcel("P1", "555-0101", "p1@example.com"))
        one.listen(ByText(SmsAdapter(SmsServiceDown())))
        one.listen(log)
        for new in TO_THE_DOOR:
            try:
                one.move("P1", new)
            except ConnectionError:
                pass
        print("Status:", one.status("P1").value, "| lines in the log:",
              len(log.lines))
