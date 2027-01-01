# Delivery Slots: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

All the free times of one van, for one day.

The catch: you can't edit any class that is already written.

**Hint:** walk through the day from one booking to the next, and think about what comes after the last one.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version. It asks two questions, and forgets a third. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [clock.py](clock.py) | Short way to write a time of day |
| [step6_depot.py](step6_depot.py) | Vans, opening hours and travel time. It has a bug (step 7). |
| [time_slot.py](time_slot.py) | A stretch of time that can't be wrong, because it checks itself. |
| [depot.py](depot.py) | **The final depot: keep the real slot, widen only to compare.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | Two parcels in one van, then the slot nobody could book. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_depot.py](test_depot.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Routes and traffic.** Travel is always 30 minutes.
- **Time zones.** Save times in UTC, and turn them into local time for people.
