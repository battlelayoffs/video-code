"""Check your code against the video.

    python check.py 1           checks level1.py
    python check.py 1 answer    runs the same checks on our answer
"""

import importlib.util
import sys
import traceback
from datetime import date
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from cart import Cart, CartItem  # noqa: E402

DAY_15, DAY_16 = date(2026, 12, 15), date(2026, 12, 16)


def one(name, price, quantity=1):
    return Cart((CartItem(name, D(price), quantity),))


BAG, SHIRTS = one("bag", "1100"), one("shirt", "500", 3)


# Each check: what it says, a function that runs your code, the right answer, a hint
def level_1(mine):
    total = mine.total
    return [
        ("Bag, 1100", lambda: total(BAG), 990, "10% first. Is 1,000 or more still left after that?"),
        ("3 shirts, 500 each", lambda: total(SHIRTS), 900, "The free shirt comes off first, then the 10%."),
        ("7 shirts, 500 each", lambda: total(one("shirt", "500", 7)), 2050, "7 shirts are 2 full groups of 3, so 2 are free."),
        ("Pen, 10.05", lambda: total(one("pen", "10.05")), "9.05", "Round once, at the end, with to_paise(). Python's round() doesn't always send half up."),
    ]


def level_2(mine):
    total = mine.total
    return [
        ("3 shirts, 15 Dec", lambda: total(SHIRTS, DAY_15), 900, "15 December still counts."),
        ("3 shirts, 16 Dec", lambda: total(SHIRTS, DAY_16), 1180, "No free shirt any more, and the 10% stops at 120."),
        ("Best only, 15 Dec", lambda: total(SHIRTS, DAY_15, best_only=True), 1000, "Work out all three amounts, then use only the biggest."),
        ("Best only, 16 Dec", lambda: total(SHIRTS, DAY_16, best_only=True), 1300, "The free shirt is worth 0 today, so 200 off is the best."),
        ("Best only, bag 5000", lambda: total(one("bag", "5000"), DAY_16, best_only=True), 4800, "Is the limit of 120 in both paths?"),
    ]


def level_3(mine):
    from offers import BestOf, FlatOff, InOrder, PercentOff

    ten, flat = PercentOff(D(10)), FlatOff(D(200), minimum=D(1000))
    off = lambda offer, cart: offer.amount_off(cart, cart.subtotal)  # noqa: E731
    big = one("bag", "2000")
    return [
        ("10% of 1500, up to 120", lambda: off(mine.UpTo(ten, D(120)), SHIRTS), 120, "Return the smaller one: the answer from inside, or the limit."),
        ("10% of 1100, up to 120", lambda: off(mine.UpTo(ten, D(120)), BAG), 110, "Under the limit, pass the answer on unchanged."),
        ("Inside best of", lambda: off(BestOf([mine.UpTo(ten, D(120)), flat]), big), 200, "UpTo has to answer the same question as every offer."),
        ("Around a whole group", lambda: off(mine.UpTo(InOrder([ten, flat]), D(250)), big), 250, "Don't look at what is inside. Just ask it."),
    ]


def level_4(mine):
    from offers import BuyGetFree, FlatOff, InOrder, PercentOff

    off = lambda offer, cart: offer.amount_off(cart, cart.subtotal)  # noqa: E731
    group = InOrder([BuyGetFree("shirt", 2, 1), PercentOff(D(10)), FlatOff(D(200), D(1000))])
    return [
        ("700 off a cart of 1000", lambda: off(mine.NeverMoreThan(FlatOff(D(700), D(0)), D(40)), one("bag", "1000")), 400, "40% of the price is the most you can give."),
        ("Exactly 40% off", lambda: off(mine.NeverMoreThan(group, D(40)), SHIRTS), 600, "600 off 1500 is exactly 40%, so it is allowed."),
        ("The limit at 30%", lambda: off(mine.NeverMoreThan(group, D(30)), SHIRTS), 450, "Use the percent you were given, not a fixed 40."),
    ]


LEVELS = {"1": level_1, "2": level_2, "3": level_3, "4": level_4}


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def where(error, path):
    """The line of your file where it stopped."""
    if isinstance(error, SyntaxError):
        return error.lineno
    lines = [f.lineno for f in traceback.extract_tb(error.__traceback__) if Path(f.filename) == path]
    return lines[-1] if lines else "?"


def main(level, answer=False):
    path = HERE / ("answers" if answer else "") / f"level{level}.py"
    print(f"Level {level}" + (", our answer" if answer else ""))
    try:
        checks = LEVELS[level](load(path))
    except Exception as error:
        print(f"  STOP  line {where(error, path)}: {type(error).__name__}: {error}")
        return 1
    passed = 0
    for name, run, right, hint in checks:
        try:
            got = run()
        except NotImplementedError:
            print(f"  Nothing to check yet. Open {path.name} and write your code.")
            return 1
        except Exception as error:
            print(f"  STOP  {name}\n        line {where(error, path)}: {type(error).__name__}: {error}")
            continue
        if got == D(right):
            passed += 1
            print(f"  PASS  {name}: {got}")
        else:
            print(f"  TRY   {name}: yours is {got}, it should be {right}\n        Hint: {hint}")
    if passed < len(checks):
        print(f"{passed} of {len(checks)}. Fix one, then run it again.")
        return 1
    print(f"{passed} of {len(checks)}. Level {level} done!")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in LEVELS:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], answer="answer" in sys.argv[2:]))
