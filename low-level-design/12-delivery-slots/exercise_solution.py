"""Practice answer: when is this van standing still?"""

from depot import Depot
from time_slot import TimeSlot


def free_time(depot: Depot, van: str, day: TimeSlot) -> list[TimeSlot]:
    free = []
    now = day.start
    for slot in depot.booked(van):
        if not slot.overlaps(day):
            continue  # a booking on another day
        if slot.start > now:
            free.append(TimeSlot(now, slot.start))
        now = max(now, slot.end)
    if now < day.end:
        free.append(TimeSlot(now, day.end))
    return free
