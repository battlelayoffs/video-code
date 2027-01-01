# Low Level Design Mock Interview: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

Send the lift with the fewest stops; if two are equal, the closer one. Five minutes.

The catch: you can't edit any class that is already written.

**Hint:** write a new chooser.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: one lift that always goes to the nearest stop. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [choosers.py](choosers.py) | Somebody pressed a button. Which lift should go? |
| [building.py](building.py) | **The building sends lifts. It never decides which one is best.** |
| [lift.py](lift.py) | **The final lift: finish one direction before you turn around.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | You are on the tenth floor. Below you, it's a busy morning. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_lifts.py](test_lifts.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Up and down buttons in the hallway.** They would go into the waiting list as a floor with a direction.
- **Weight, fire alarms, stuck doors.**
- **Many threads.** Real buttons are pressed at the same moment; the calls need a lock.
