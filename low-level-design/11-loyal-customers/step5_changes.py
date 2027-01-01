"""No bots, a report on bad lines, top customers: the obvious way."""


def loyal_customers(
    lines: list[str], skip_bots: bool = False, top: int | None = None
) -> list[str]:
    days: dict[str, set[str]] = {}
    pages: dict[str, set[str]] = {}
    bad = 0
    for line in lines:
        parts = line.split(",")
        if len(parts) != 3:
            bad += 1
            continue
        time, customer, page = parts
        if skip_bots and customer.startswith("bot"):
            continue
        days.setdefault(customer, set()).add(time[:10])
        pages.setdefault(customer, set()).add(page)
    print("Bad lines:", bad)
    if top is not None:
        return sorted(pages, key=lambda c: (-len(pages[c]), c))[:top]
    return sorted(
        c for c in days if len(days[c]) >= 2 and len(pages[c]) >= 2
    )
