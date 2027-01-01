# Rate Limiter: low level design

Code for a video in the Battle Layoffs series. This is our own design with made-up data; it doesn't show how any company builds theirs.

## Practice problem

On top of the limit for each user, a limit for the whole site.

The catch: you can't edit any class that is already written.

**Hint:** our limiter counts names. Nobody said a name has to be a person.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [step4_simple.py](step4_simple.py) | The simple version: count each user's requests in this minute. |
| [step4_main.py](step4_main.py) | Runs the simple version |
| [step5_race.py](step5_race.py) | The simple limiter with a short wait where the danger is. Without the wait the same thing can happen, only rarely. That is worse: you would never see it in a test. |
| [all_at_once.py](all_at_once.py) | Fifty requests that really do arrive together. |
| [fake_clock.py](fake_clock.py) | A clock that tests can move by hand. |
| [step6_lock.py](step6_lock.py) | The same three steps, but one request at a time. A bug is left. |
| [step6_singleton.py](step6_singleton.py) | One object for the whole program, enforced by the class itself. |
| [rate_limiter.py](rate_limiter.py) | **The final version: safe with many threads, and it forgets old users.** |
| [step6_main.py](step6_main.py) | Runs the new design |
| [main.py](main.py) | Limit 10, fifty requests: one by one, together, and with a lock. |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_rate_limiter.py](test_rate_limiter.py) | Tests for all of the above |

## Run it

From this folder, with Python 3.10 or newer and nothing to install:

```
python main.py
python -m unittest
```

## Not handled here

- **Other ways to count.** With fixed minutes, 20 requests can pass in two seconds around the turn of a minute. Sliding window and token bucket fix that.
- **Several servers.** The counts then have to live in one shared place.
