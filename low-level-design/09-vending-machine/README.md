# Vending Machine: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

A service key: while the machine is open, every button says "Being refilled" and coins come back out.

The catch: you can't edit any class that is already written.

**Hint:** what if somebody has just put in ten rupees when the key turns?

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: coins only. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_changes.py](step5_changes.py) | Cards, added the obvious way: every button asks how you are paying. |
| [change.py](change.py) | The final chain: a tube can give fewer coins if the rest gets stuck. |
| [states.py](states.py) | One class for each way the machine can feel. Same buttons in each. |
| [step6_change.py](step6_change.py) | Change from a chain of coin tubes. It has a bug (step 7). |
| [machine.py](machine.py) | **The final machine: the buttons ask whatever state it is in.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | Eight rupees of change from one 5 and four 2s. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_machine.py](test_machine.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Many buyers at once.**
- **The card reader.** Here it is a function that says yes or no.
- **A power cut between charging and dropping.** You would write down each step.
