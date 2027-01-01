# Package Tracking: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

Send text messages only when the parcel is in the van and when it is delivered.

The catch: you can't edit any class that is already written.

**Hint:** a listener can hold another listener.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: a table of allowed moves, and one text message. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_changes.py](step5_changes.py) | Email, a log and WhatsApp, added the obvious way. |
| [factory.py](factory.py) | From a name in a settings file to a listener that is ready to use. |
| [listeners.py](listeners.py) | Everyone who wants to know that a parcel has moved. |
| [senders.py](senders.py) | Stand-ins for other companies' services. They only print. |
| [step6_fat.py](step6_fat.py) | One big interface. The log has to pretend. |
| [step6_tracker.py](step6_tracker.py) | The tracker with listeners. It has a bug (step 7). |
| [tracker.py](tracker.py) | **The final tracker: one broken listener can't stop the others.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | The SMS service is down. What does our system believe? |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_tracker.py](test_tracker.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Sending from a second program.** What was missed lives in memory; a big system saves it with the move (an outbox).
- **`WhatsAppLibrary` is made up.** It stands in for any foreign library and isn't WhatsApp's real interface.
