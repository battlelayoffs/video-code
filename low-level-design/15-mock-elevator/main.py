"""You are on the tenth floor. Below you, it's a busy morning."""

from lift import Lift
from step4_simple import NearestLift


def steps_until_ten(lift: NearestLift, most: int = 1000) -> int | None:
    lift.waiting.add(10)
    for step in range(most):
        if step % 2 == 0:  # somebody down there presses again
            lift.waiting.add(step // 2 % 4)
        if lift.step() and lift.floor == 10:
            return step
    return None


if __name__ == "__main__":
    print("Nearest first: ", steps_until_ten(NearestLift(1)))
    print("One direction: ", steps_until_ten(Lift(1)))
