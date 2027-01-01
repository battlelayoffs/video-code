from clock import at
from depot import Depot
from step6_depot import NoVan
from time_slot import TimeSlot

if __name__ == "__main__":
    depot = Depot(["V1", "V2"])
    for start, end in (("10:00", "11:00"), ("9:00", "12:00"),
                       ("11:30", "12:30"), ("11:15", "12:00")):
        try:
            van = depot.book(TimeSlot(at(start), at(end)))
        except NoVan as error:
            van = str(error)
        print(f"{start} to {end}: {van}")
