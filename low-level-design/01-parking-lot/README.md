# Parking lot: low level design

Design a parking lot one step at a time: start simple, then change it when the requirements change.

## Practice problem

All three sites (mall, airport, stadium) want a grace period: **leave within 15 minutes and you pay zero.** After that, the normal price applies.

The catch: you can't edit any of the three pricing classes.

**Hint:** your new class can be a pricing strategy too, and hold another one inside it.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step3_open_counter.py](step3_open_counter.py) | The mistake: anyone can change the count, so it ends up wrong |
| [step4_simple.py](step4_simple.py) | The simplest version that works, with no patterns |
| [step4_main.py](step4_main.py) | Who creates each object, and where it goes |
| [step5_electric.py](step5_electric.py) | Electric cars, added with four new lines |
| [step6_if_else.py](step6_if_else.py) | A price per site, using one more `if` each time |
| [parking_lot.py](parking_lot.py) | **The final design**, with the Strategy pattern |
| [main.py](main.py) | The final design running at three sites |
| [step7_unpaid_bug.py](step7_unpaid_bug.py) | The bug: the car leaves and nobody pays |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_parking_lot.py](test_parking_lot.py) | Tests for all of the above |

## Run it

From this folder:

```
python main.py
python -m unittest -v
```

`main.py` prints `[520, 600, 150]`: what a car pays after 26 hours at the mall, the airport and the stadium. Prices are made up for the example.
