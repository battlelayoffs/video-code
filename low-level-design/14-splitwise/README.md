# Splitwise: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

Pay for the nights you stayed (4, 2 and 1).

The catch: you can't edit any class that is already written.

**Hint:** the steps are already there. You only have to fill the gap, and think about what to check.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: every bill is split equally. Money is in paise. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_children.py](step5_children.py) | One child class for every way to split. It looks tidy. |
| [samples.py](samples.py) | One trip, four friends, nine bills. In paise, so 250_000 is 2,500. |
| [splits.py](splits.py) | The final splits. The steps are written once, in the parent. |
| [step6_splits.py](step6_splits.py) | Ways to split, each written on its own. Two have the same bug (step 7). |
| [group.py](group.py) | **Bills, who is owed what, and the payments that make everyone even.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | Nine bills and three payments, then a hundred rupees between three. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_splits.py](test_splits.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Several currencies.**
- **Moving real money.** We only say who should pay whom.
- **The very smallest number of payments.** `settle()` needs at most one less than there are people, and sometimes one fewer would do.
