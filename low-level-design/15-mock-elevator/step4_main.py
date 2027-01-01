from step4_simple import NearestLift

if __name__ == "__main__":
    lift = NearestLift(floor=0)
    lift.waiting.add(4)
    lift.inside.add(2)
    while lift.stops:
        if lift.step():
            print("Doors open at floor", lift.floor)
