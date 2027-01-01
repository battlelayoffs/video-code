"""The hold runs out four seconds before the payment."""

import desk
import step6_desk
from fakes import Bank, FakeClock
from show import SeatTaken, Show

if __name__ == "__main__":
    for module in (step6_desk, desk):
        clock, bank = FakeClock(), Bank()
        show = Show({"F7": "normal"}, clock)
        one = module.BookingDesk(show, {"normal": 250}, bank)
        one.choose(["F7"], "C1")
        clock.skip(minutes=10)
        one.choose(["F7"], "C2")
        clock.skip(seconds=4)
        try:
            one.pay(["F7"], "C1")
        except SeatTaken:
            pass
        print("C1 paid:", bank.taken.get("C1", 0), "| F7 belongs to:",
              show.owner("F7"))
