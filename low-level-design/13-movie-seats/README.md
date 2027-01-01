# Movie Ticket Booking: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

Find N free seats side by side in one row.

The catch: you can't edit any class that is already written.

**Hint:** walk along the row and count. What happens to your count when somebody is sitting there?

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: is it free? Pay. Sold. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_screens.py](step5_screens.py) | Three screens, and each one knows every step. Can you spot the odd one? |
| [fakes.py](fakes.py) | A clock we can move, and a bank that only remembers. |
| [show.py](show.py) | The seats of one show. This is the only place where they change. |
| [step6_desk.py](step6_desk.py) | One door for every screen. It has a bug (step 7). |
| [desk.py](desk.py) | **The final desk: hold first, then charge, and refund if it goes wrong.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | The hold runs out four seconds before the payment. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_booking.py](test_booking.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **A crash right after charging.** Write down what you are about to charge, and check it after the restart.
- **Several servers.** The lock then has to be in the database.
- **Choosing films, many halls, discounts.**
