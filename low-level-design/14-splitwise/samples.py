"""One trip, four friends, nine bills. In paise, so 250_000 is 2,500."""

from group import Expense, Group
from splits import Equal

FRIENDS = ("A", "B", "C", "D")
BILLS = [
    ("train", "A", 250_000), ("hotel", "B", 960_000), ("lunch", "C", 84_000),
    ("taxi", "A", 36_000), ("dinner", "D", 152_000), ("museum", "C", 80_000),
    ("boat", "B", 200_000), ("snacks", "D", 18_000), ("petrol", "A", 120_000),
]


def trip() -> Group:
    group = Group()
    for what, paid_by, total in BILLS:
        group.add(Expense(what, paid_by, total, FRIENDS, Equal()))
    return group
