"""Two parcels in one van, then the slot nobody could book."""

import depot
import step6_depot
from clock import at
from step4_simple import SimpleVan
from time_slot import TimeSlot

if __name__ == "__main__":
    van = SimpleVan()
    print("10 to 11:", van.book(at("10:00"), at("11:00")))
    print("9 to 12: ", van.book(at("9:00"), at("12:00")))
    for module in (step6_depot, depot):
        one = module.Depot(["V1"])
        for start, end in (("9:00", "10:00"), ("12:00", "13:00"),
                           ("13:30", "14:30")):
            try:
                answer = one.book(TimeSlot(at(start), at(end)))
            except (step6_depot.Closed, step6_depot.NoVan) as error:
                answer = str(error)
            print(f"{start}: {answer}")
