from building import Building
from choosers import Closest
from lift import Lift

if __name__ == "__main__":
    lifts = [Lift(0), Lift(9), Lift(5)]
    building = Building(lifts, Closest())
    print("Floor 8 gets lift", lifts.index(building.call(8)))
    print("Floor 1 gets lift", lifts.index(building.call(1)))
    building.take_out(lifts[1])  # it breaks down before it gets there
    print("Floor 8 now waits for lift",
          [n for n, lift in enumerate(lifts) if 8 in lift.waiting])
