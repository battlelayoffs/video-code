# Parcel locker: low level design

Design a parcel locker station one step at a time: store and pick up first, then a rule about time that is hard to test. This is our own design, not how any company builds theirs.

## Practice problem

Somebody is guessing codes at the keypad. Add this rule: **after three wrong codes in a row, the keypad is blocked for five minutes.** Even the right code has to wait.

Two details: a successful pickup sets the count back to zero, and an expired code doesn't count as a wrong one.

The catch: you can't edit any class that is already written.

**Hint:** you need something that changes state, and a clock you can move.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simplest version that works: store and pick up |
| [step4_screens.py](step4_screens.py) | The two screens, which turn errors into sentences |
| [step4_main.py](step4_main.py) | Creating the lockers and the station, then using them |
| [step5_returns.py](step5_returns.py) | The three-day rule, written the obvious way. Hard to test |
| [step5_main.py](step5_main.py) | A first try, just after storing: nothing goes back yet |
| [fake_clock.py](fake_clock.py) | A clock for tests that moves only when told to |
| [step6_clock.py](step6_clock.py) | The clock is handed in. It still frees lockers too early |
| [step6_main.py](step6_main.py) | The three-day test, which shows that problem |
| [step6_driver.py](step6_driver.py) | A locker is free only when a person empties it. Two parcels can still get the same code |
| [step6_driver_main.py](step6_driver_main.py) | The same story, now correct |
| [locker_station.py](locker_station.py) | **The final design** |
| [screens.py](screens.py) | The screens, with the "too late" message |
| [main.py](main.py) | The final design running |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_locker_station.py](test_locker_station.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Two drivers in the same second.** Both could be given the same locker. A lock fixes it: one goes first, the other waits.
- **A customer who opens the door and leaves the parcel inside.** A door sensor would catch it.
- **Thousands of lockers.** Keep a list of free lockers per size instead of looking through all of them.
