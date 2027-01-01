from group import Expense, Group
from splits import Equal, Percent

if __name__ == "__main__":
    group = Group()
    everyone = ("A", "B", "C")
    group.add(Expense("dinner", "A", 90_000, everyone, Equal()))
    group.add(Expense("flat", "B", 200_000, everyone,
                      Percent({"A": 50, "B": 30, "C": 20})))
    for person, paise in group.balances().items():
        print(person, paise / 100)
    for p in group.settle():
        print(f"{p.payer} pays {p.to}: {p.amount / 100}")
