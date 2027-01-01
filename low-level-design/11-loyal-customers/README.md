# Loyal Customers from Logs: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

A step that reports progress every 100,000 visits and changes nothing else; it must survive two walks.

The catch: you can't edit any class that is already written.

**Hint:** look at `Without`.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: everything in one function, all lines in memory. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_changes.py](step5_changes.py) | No bots, a report on bad lines, top customers: the obvious way. |
| [memory.py](memory.py) | How much memory: a list of all visits, or one visit at a time? |
| [samples.py](samples.py) | Two small log files. Each line: time, customer, page. |
| [steps.py](steps.py) | Small steps. Each one takes things one by one, and passes them on. |
| [visit_log.py](visit_log.py) | **The final version: something you can walk through again and again.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | The same visits, asked twice. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_visits.py](test_visits.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Files spread over many computers**, and visits that arrive live.
- **`bad_lines` is right only after a full walk.**
- **Time zones.** The day is the one written in the log.
