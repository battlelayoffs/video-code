# Inventory with Undo: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

Set the count to the number somebody counted by hand, and make it work with undo.

The catch: you can't edit any class that is already written.

**Hint:** the new number alone isn't enough to go back.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: count what is on the shelf. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_copies.py](step5_copies.py) | Undo the obvious way: copy everything before every action. |
| [actions.py](actions.py) | Each action is an object that knows how to do itself, and take it back. |
| [step6_history.py](step6_history.py) | Undo and redo. It has a bug (step 7). |
| [history.py](history.py) | **The final history: a new action ends the old future.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | The order that half happened, then the redo from another life. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_history.py](test_history.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Several people at the same moment.**
- **A restart.** Nothing is saved to disk; a database transaction does that part.
