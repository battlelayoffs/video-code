"""Bills, who is owed what, and the payments that make everyone even."""

from dataclasses import dataclass

from splits import Split


@dataclass(frozen=True)
class Expense:
    what: str
    paid_by: str
    total: int  # in paise
    people: tuple[str, ...]
    split: Split  # an expense HAS a way to split


@dataclass(frozen=True)
class Payment:
    payer: str
    to: str
    amount: int


class Group:
    def __init__(self) -> None:
        self._expenses: list[Expense] = []

    def add(self, expense: Expense) -> None:
        if expense.total <= 0:
            raise ValueError("A bill has to be above zero")
        expense.split.shares(expense.total, list(expense.people))  # or error
        self._expenses.append(expense)

    def balances(self) -> dict[str, int]:
        """Above zero: gets money back. Below zero: has to pay."""
        result: dict[str, int] = {}
        for e in self._expenses:
            result[e.paid_by] = result.get(e.paid_by, 0) + e.total
            shares = e.split.shares(e.total, list(e.people))
            for person, share in shares.items():
                result[person] = result.get(person, 0) - share
        return result

    def settle(self) -> list[Payment]:
        balance = self.balances()
        payments = []
        while any(balance.values()):
            gets = max(balance, key=balance.__getitem__)
            pays = min(balance, key=balance.__getitem__)
            amount = min(balance[gets], -balance[pays])
            balance[gets] -= amount
            balance[pays] += amount
            payments.append(Payment(pays, gets, amount))
        return payments
