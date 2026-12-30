# Music player: object-oriented Python, one break at a time

The code of the foundation video of the Low Level Design series. Each file holds only ideas taught by that point.

## Practice problem

Close this folder's code first. In an empty file, write a class called `PlayCounter`:

- `count(title)`: how often "next" picked it. A title that never came up gives 0.
- `hear(title)`: one more time for this title.

Then hand it to the player with `player.on_change(counter.hear)`, without brackets after `hear`. Don't edit the player. With Song A and Song B in the queue, press next twice: `count` should say 1 for each, and 0 for Song Z ([main9.py](main9.py)).

Try it, then open [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows | Run it with |
|---|---|---|
| [step1_lists.py](step1_lists.py) | Two lists that get out of step | itself |
| [step1_song.py](step1_song.py) | The first class, with `__init__` and `self` | [main1.py](main1.py) |
| [step1_dataclass.py](step1_dataclass.py) | The same class as a frozen dataclass | [main1_frozen.py](main1_frozen.py) |
| [step2_mistake.py](step2_mistake.py) | A method that forgot `self` | [main2_mistake.py](main2_mistake.py) |
| [step2_player.py](step2_player.py) | The first player, with every field open | [main2_guard.py](main2_guard.py), [main2.py](main2.py), [main3_open.py](main3_open.py) |
| [step3_set_volume.py](step3_set_volume.py), [step3_player.py](step3_player.py) | Private fields, properties, an enum for the state | [main3_set.py](main3_set.py), [main3_volume.py](main3_volume.py), [main3_start.py](main3_start.py), [main3_state.py](main3_state.py) |
| [step4_no_guard.py](step4_no_guard.py) | A queue, and a crash when it is empty | [main4_no_guard.py](main4_no_guard.py) |
| [errors.py](errors.py), [screen.py](screen.py) | Named errors, and the button that catches them | [main4.py](main4.py) |
| [step4_player.py](step4_player.py) | **The simple version that works** | [main4_error.py](main4_error.py), [main4.py](main4.py) |
| [step5_radio.py](step5_radio.py) | A radio that inherits a button it can't keep | [main5.py](main5.py) |
| [step5_refuses.py](step5_refuses.py) | The child refuses to skip, and the screen crashes (the Liskov break) | itself |
| [step6_player.py](step6_player.py) | One promise, two classes that keep it | [main6_song.py](main6_song.py), [main6_radio.py](main6_radio.py), [main6.py](main6.py) |
| [speaker.py](speaker.py), [step7_inside.py](step7_inside.py) | A player that builds its own speaker | [main7_inside.py](main7_inside.py) |
| [fake_speaker.py](fake_speaker.py), [step7_player.py](step7_player.py) | The speaker is handed in | [main7.py](main7.py) |
| [step8_modes.py](step8_modes.py) | "Repeat one" as a mode and an `if` | itself |
| [player.py](player.py) | **The final player** | [main8_rules.py](main8_rules.py), [main8_brackets.py](main8_brackets.py) |
| [listeners.py](listeners.py) | Two listeners | [main8_listeners.py](main8_listeners.py) |
| [library.py](library.py) | Find an item by its title; count its likes | [main9_library.py](main9_library.py), [main9_likes.py](main9_likes.py) |
| [exercise_solution.py](exercise_solution.py) | The practice answer, handed to the player | [main9.py](main9.py) |

## Tests

Python 3.10 or newer; the player itself needs nothing installed.

```
uv run --no-project --with pytest python -m pytest
```

## Not handled here

- **Time doesn't pass.** The position moves only when somebody skips. A real speaker would report it.
- **The speaker ignores the volume.** The volume is there to teach a guard.
- **Two items with the same title.** In the library, the new item replaces the old one, and its likes go back to 0. A real one would use an ID.
- **The first song isn't announced.** Listeners hear only what "next" picks. A full player would tell them about the first song too.
- **"Repeat one" announces the same title again**, although the song didn't change.
- **A listener that fails** stops the ones after it from hearing.
- **`FakeSpeaker` runs, but the type hint names `Speaker`,** so a type checker complains. A bigger program would give both a promise, like `Playable`.
- **`Playable` checks only the method.** Python refuses a child without `land_at`, but not one without a `title`.
- **A rule that returns a place outside the queue** ends in Python's own `IndexError` the next time somebody needs the current item. The player trusts its rule.
- **A speaker that fails** leaves the state at `PLAYING`, although there is no sound.
- **`skip_button(player, 0)` crashes with `ValueError`.** The screen catches player errors; a wrong number is a mistake in the code that calls it.
- **Threads.** Two threads that use one player at the same time need a lock. The rate limiter episode teaches that.
