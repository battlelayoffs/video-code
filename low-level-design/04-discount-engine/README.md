# Discount engine: low level design

Design a discount engine one step at a time: three offers in one function first, then rules that keep arriving. This is our own design, not how any shop builds theirs.

## Write along with the video

The [practice](practice/) folder has four levels. The video stops at the first three; the fourth is the challenge at the end.

| Level | Open | You write | Then run, inside `practice` |
|---|---|---|---|
| 1. Make it work | [level1.py](practice/level1.py) | One function, `total()`, with three offers | `python check.py 1` |
| 2. The rules change | [level2.py](practice/level2.py) | Three changes to that function | `python check.py 2` |
| 3. A case for an offer | [level3.py](practice/level3.py) | One small class, `UpTo` | `python check.py 3` |
| 4. The challenge | [level4.py](practice/level4.py) | The practice problem below | `python check.py 4` |

The check says `PASS`, or shows what came out and gives a hint. Each level starts from a file that is ready to go, so you can skip one. Our answers are in [practice/answers](practice/answers/); `python check.py 1 answer` runs the same checks on them.

## Practice problem

Offers are piling up and somebody nearly got a cart for free. Add this rule: **whatever the offers say, a customer never gets more than 40% off the whole cart.**

The catch: you can't edit any class that is already written.

**Hint:** a group of offers is also an offer.

Try it first in [practice/level4.py](practice/level4.py), then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The cart, and three offers in one function |
| [step4_money.py](step4_money.py) | Why money is never a `float` |
| [step4_main.py](step4_main.py) | Two carts through the simple version |
| [step5_changes.py](step5_changes.py) | "Best offer only", "1 to 15 December" and "up to 120", added the obvious way |
| [step6_checkout.py](step6_checkout.py) | The first checkout. Its receipt can be one paisa out |
| [step6_main.py](step6_main.py) | Two orders, two prices; then the best offer, before and after 15 December |
| [discount_engine.py](discount_engine.py) | **The final design** |
| [main.py](main.py) | The paisa bug, then the fix |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_discount_engine.py](test_discount_engine.py) | Tests for all of the above |
| [test_practice.py](test_practice.py) | Tests for the practice levels |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Offers on one category**, such as 10% off books only. Once offers follow each other, each item needs its own running price.
- **Mixing shirts at different prices** in one "buy 2, get 1 free". Each line of the cart is counted on its own, so two shirts at 500 and one at 300 get nothing free. If they should count together, ask which one is free.
- **Coupon codes and usage limits**, such as "first 1,000 customers".
- **Tax and delivery.**
