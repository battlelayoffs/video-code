"""Step 6, the obvious fix: one more `if` per site. It works, and it is the cost we want to show."""

import math
from datetime import datetime

from step4_simple import RATE_PER_HOUR, Ticket


def fee_for(site: str, ticket: Ticket, left_at: datetime) -> int:
    seconds = (left_at - ticket.entered_at).total_seconds()
    if site == "mall":
        hours = max(1, math.ceil(seconds / 3600))
        return hours * RATE_PER_HOUR[ticket.vehicle_type]
    elif site == "airport":
        days = max(1, math.ceil(seconds / 86400))
        return days * 300
    elif site == "stadium":
        return 150
    raise ValueError(f"Unknown site: {site}")
