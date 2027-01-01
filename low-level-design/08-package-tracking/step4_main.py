from step4_simple import MoveError, SimpleTracker, Status

if __name__ == "__main__":
    tracker = SimpleTracker(lambda parcel, text: print(f"  SMS: {text}"))
    tracker.add("P1")
    for new in (Status.SHIPPED, Status.IN_VAN, Status.DELIVERED):
        tracker.move("P1", new)
    try:
        tracker.move("P1", Status.ORDERED)
    except MoveError as error:
        print("Refused:", error)
