"""Nine bills and three payments, then a hundred rupees between three."""

import splits
import step6_splits
from samples import BILLS, FRIENDS, trip

if __name__ == "__main__":
    print(len(BILLS), "bills,", len(BILLS) * (len(FRIENDS) - 1), "small debts")
    for p in trip().settle():
        print(f"{p.payer} pays {p.to}: {p.amount / 100}")
    for module in (step6_splits, splits):
        shares = module.Equal().shares(10_000, ["A", "B", "C"])
        print(shares, "adds up to", sum(shares.values()))
