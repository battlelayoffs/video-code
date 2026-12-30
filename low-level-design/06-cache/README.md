# Cache: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

Throw out the page that was used least often; if two are equal, the one that was added first goes.

The catch: you can't edit any class that is already written.

**Hint:** count.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: keep the newest used keys, drop the oldest used. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_skip_big.py](step5_skip_big.py) | The perfect child class. It is a cache, and it changes one method. |
| [catalog.py](catalog.py) | The slow catalog, and a proxy that stands in front of it. |
| [policies.py](policies.py) | Who has to leave when the cache is full? |
| [step6_cache.py](step6_cache.py) | The cache with a policy plugged in. It has a bug (step 7). |
| [cache.py](cache.py) | **The final cache.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | The value that disappears, then the eviction nobody needed. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_cache.py](test_cache.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Why `OrderedDict` and not a plain `dict`

Both keep the order. But a plain `dict` gets slow at finding its first key after many keys were deleted from the front, which is what a full cache does all day. `OrderedDict` stays fast.

## Not handled here

- **How long a page may be kept.** A price in the cache can be old.
- **Many threads at once.** The next video covers locks.
- **Python's own cache.** `functools.lru_cache` does this for functions; look there first at work.
