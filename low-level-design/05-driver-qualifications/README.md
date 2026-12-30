# Driver qualifications: low level design

Decide whether a driver may drive today, and say why not. The rules differ by country and keep changing. This is our own design, and every rule in it is made up: it isn't legal advice.

## Practice problem

A driver finds out their licence has run out on the morning of a shift. Fix that: **find every driver who can drive today, but won't be able to a week from today, and say why.**

The catch: you can't edit any class that is already written.

**Hint:** look at what `check` takes in.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The driver, and two countries in one yes-or-no function |
| [step4_main.py](step4_main.py) | Two drivers through the simple version |
| [step5_changes.py](step5_changes.py) | "Say why", "add the UK" and "stop suspended drivers", added the obvious way |
| [hr_system.py](hr_system.py) | Stands in for another team's system that a test can't reach |
| [rules.py](rules.py) | Rules that give a reason |
| [any_of.py](any_of.py) | If they ask: one document or another, as one more rule |
| [step6_suspensions.py](step6_suspensions.py) | A test list and the HR system, both plugged in to our interface. The HR plug lets drivers through if HR changes a word |
| [country_rules.py](country_rules.py) | Which rules apply in which country |
| [step6_checker.py](step6_checker.py) | The first checker. It says yes when a country has no rules |
| [step6_main.py](step6_main.py) | Three drivers, each with their reasons |
| [step6_objects.py](step6_objects.py) | Creates the objects, for tests and for real |
| [driver_checker.py](driver_checker.py) | **The final checker** |
| [suspensions.py](suspensions.py) | **The final HR plug**: a word it doesn't know is an error |
| [main.py](main.py) | The 12-year-old, before and after the fix |
| [samples.py](samples.py) | The drivers used in the video |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_driver_checker.py](test_driver_checker.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Storing and renewing documents.** We only read them.
- **Which day it is for the driver.** Midnight comes at different times in different countries, so the caller passes the driver's local date.
- **Reasons in other languages.** For that, return a code plus its details, and turn it into words at the edge.
