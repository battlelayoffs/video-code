"""Run: python -m unittest   (from this folder, nothing to install)"""

import itertools
import unittest

import step6_tracker
import tracker
from exercise_solution import OnlyWhen
from factory import MAKERS, make_listener
from listeners import (
    ByEmail, ByText, Listener, Log, Moved, Parcel, SmsAdapter, WhatsAppAdapter,
)
from senders import SmsServiceDown
from step4_simple import NEXT, MoveError, SimpleTracker, Status
from step5_changes import BusyTracker
from step6_fat import LogChannel
from step6_main import build_tracker

P1 = Parcel("P1", "555-0101", "p1@example.com")
ROUTE = (Status.SHIPPED, Status.IN_VAN, Status.DELIVERED)


class Spy:
    def __init__(self):
        self.got = []

    def send(self, *args):
        self.got.append(args)

    push = send


def with_listeners(module, *listeners):
    one = module.Tracker()
    one.add(P1)
    for listener in listeners:
        one.listen(listener)
    return one


class Hook(unittest.TestCase):
    def test_a_failed_text_undelivers_the_parcel(self):
        simple = SimpleTracker(lambda parcel, text: None)
        simple.add("P1")
        simple.move("P1", Status.SHIPPED)
        simple.move("P1", Status.IN_VAN)
        simple._send_sms = SmsServiceDown().send
        with self.assertRaises(ConnectionError):
            simple.move("P1", Status.DELIVERED)
        self.assertEqual(simple.status("P1"), Status.IN_VAN)

    def test_the_busy_version_has_it_too(self):
        busy = BusyTracker(SmsServiceDown())
        with self.assertRaises(ConnectionError):
            busy.move("P1", Status.SHIPPED)
        self.assertEqual(busy._status["P1"], Status.ORDERED)
        self.assertEqual(busy._log, [])


class Moves(unittest.TestCase):
    def test_only_moves_in_the_table_are_allowed(self):
        for old, new in itertools.product(Status, Status):
            one = with_listeners(tracker)
            one._status["P1"] = old
            with self.subTest(old=old, new=new):
                if new in NEXT[old]:
                    one.move("P1", new)
                    self.assertEqual(one.status("P1"), new)
                else:
                    with self.assertRaises(MoveError):
                        one.move("P1", new)
                    self.assertEqual(one.status("P1"), old)


class Listeners(unittest.TestCase):
    def test_each_channel_gets_its_own_shape(self):
        text, email, whatsapp, log = Spy(), Spy(), Spy(), Log()
        one = with_listeners(
            tracker, ByText(SmsAdapter(text)), ByEmail(email),
            ByText(WhatsAppAdapter(whatsapp)), log)
        one.move("P1", Status.SHIPPED)
        words = "Your parcel is shipped"
        self.assertEqual(text.got, [("555-0101", words)])
        self.assertEqual(email.got, [("p1@example.com", words, words)])
        self.assertEqual(whatsapp.got, [({"to": "555-0101", "body": words},)])
        self.assertEqual(log.lines, ["P1: shipped"])

    def test_the_big_interface_makes_the_log_pretend(self):
        with self.assertRaises(NotImplementedError):
            LogChannel().send_text("555-0101", "hello")

    def test_factory(self):
        for name in MAKERS:
            self.assertIsInstance(make_listener(name), Listener)
        with self.assertRaises(ValueError):
            make_listener("fax")
        self.assertEqual(len(build_tracker()._listeners), 3)


class BugHunt(unittest.TestCase):
    def test_one_broken_listener_stops_the_rest(self):
        log = Log()
        one = with_listeners(step6_tracker, ByText(SmsAdapter(SmsServiceDown())), log)
        with self.assertRaises(ConnectionError):
            one.move("P1", Status.SHIPPED)
        self.assertEqual(one.status("P1"), Status.SHIPPED)
        self.assertEqual(log.lines, [])

    def test_final_tells_everyone_and_keeps_what_was_missed(self):
        log, sms = Log(), SmsAdapter(SmsServiceDown())
        one = with_listeners(tracker, ByText(sms), log)
        for new in ROUTE:
            one.move("P1", new)
        self.assertEqual(len(log.lines), 3)
        self.assertEqual(len(one.missed), 3)
        one.try_again()
        self.assertEqual(len(one.missed), 3)
        sms._service = spy = Spy()  # the service is back
        one.try_again()
        self.assertEqual((len(one.missed), len(spy.got)), (0, 3))


class Exercise(unittest.TestCase):
    def test_only_the_moves_that_matter(self):
        log = Log()
        one = with_listeners(
            tracker, OnlyWhen(log, {Status.IN_VAN, Status.DELIVERED}))
        for new in ROUTE:
            one.move("P1", new)
        self.assertEqual(log.lines, ["P1: in the van", "P1: delivered"])


if __name__ == "__main__":
    unittest.main()
