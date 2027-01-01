"""The simple version: everything in one function, all lines in memory."""


def loyal_customers(lines: list[str]) -> list[str]:
    days: dict[str, set[str]] = {}
    pages: dict[str, set[str]] = {}
    for line in lines:
        parts = line.split(",")
        if len(parts) != 3:
            continue
        time, customer, page = parts
        days.setdefault(customer, set()).add(time[:10])
        pages.setdefault(customer, set()).add(page)
    return sorted(
        c for c in days if len(days[c]) >= 2 and len(pages[c]) >= 2
    )
