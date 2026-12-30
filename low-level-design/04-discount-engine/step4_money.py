"""Why money is never a float."""

from decimal import Decimal

from step4_simple import to_paise

if __name__ == "__main__":
    print(0.1 + 0.2)
    print(Decimal("0.1") + Decimal("0.2"))
    print(round(2.675, 2))
    print(to_paise(Decimal("2.675")))
    # Exactly half: round() goes to the even digit, we go up.
    print(round(Decimal("0.505"), 2))
    print(to_paise(Decimal("0.505")))
