from desk import BookingDesk
from fakes import Bank, FakeClock
from show import SeatTaken, Show

SEATS = {"F6": "normal", "F7": "normal", "F8": "normal", "A1": "vip"}
PRICES = {"normal": 250, "vip": 500}

if __name__ == "__main__":
    clock, bank = FakeClock(), Bank()
    desk = BookingDesk(Show(SEATS, clock), PRICES, bank)
    print("C1 chooses F7 and A1:", desk.choose(["F7", "A1"], "C1"))
    try:
        desk.choose(["F6", "F7"], "C2")
    except SeatTaken as seat:
        print("C2 can't have", seat)
    print("C2 chooses F6:", desk.choose(["F6"], "C2"))
    desk.pay(["F7", "A1"], "C1")
    print("Money taken:", bank.taken)
