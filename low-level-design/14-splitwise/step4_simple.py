"""The simple version: every bill is split equally. Money is in paise."""


def balances(
    bills: list[tuple[str, int]], people: list[str]
) -> dict[str, int]:
    """Above zero: gets money back. Below zero: has to pay."""
    result = {person: 0 for person in people}
    for paid_by, total in bills:
        result[paid_by] += total
        for person in people:
            result[person] -= total // len(people)
    return result
