from clock import at
from step4_simple import SimpleVan

if __name__ == "__main__":
    van = SimpleVan()
    print("10 to 11:      ", van.book(at("10:00"), at("11:00")))
    print("10:30 to 11:30:", van.book(at("10:30"), at("11:30")))
    print("11 to 12:      ", van.book(at("11:00"), at("12:00")))
