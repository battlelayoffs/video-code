# Battle Layoffs: video code

Code and practice answers from the [Battle Layoffs](https://www.youtube.com/@BattleLayoffs) YouTube channel: system design, AI engineering and DSA for working engineers.

Each video with code has its own folder here, with a short guide and tests you can run.

## Low level design

Low level design means deciding which classes a program needs, what each one does, and how they talk to each other.

| # | Problem | What it teaches | Practice answer |
|---|---|---|---|
| 0 | [Music player](low-level-design/00-oop-foundations/) (start here if classes are new to you) | Classes and objects, inheritance, dependency injection, the Strategy and Observer patterns, SOLID | [Count how often each song plays](low-level-design/00-oop-foundations/exercise_solution.py) |
| 1 | [Parking lot](low-level-design/01-parking-lot/) | Finding classes, encapsulation, the Strategy pattern | [Free first 15 minutes](low-level-design/01-parking-lot/exercise_solution.py) |
| 2 | [File search](low-level-design/02-file-search/) | Abstraction, polymorphism, open/closed, the Composite and Builder patterns | [Flag suspicious files](low-level-design/02-file-search/exercise_solution.py) |
| 3 | [Parcel locker (Amazon Locker)](low-level-design/03-amazon-locker/) | Objects that change state, single responsibility, named errors, dependency injection | [Block the keypad after three wrong codes](low-level-design/03-amazon-locker/exercise_solution.py) |
| 4 | [Discount engine](low-level-design/04-discount-engine/) | Exact money, the Composite and Decorator patterns | [Never more than 40% off](low-level-design/04-discount-engine/exercise_solution.py) |
| 5 | [Driver check](low-level-design/05-driver-qualifications/) | Rules that say why, rules as a table, dependency inversion | [Warn a week before a licence runs out](low-level-design/05-driver-qualifications/exercise_solution.py) |
| 6 | [Cache](low-level-design/06-cache/) | Liskov substitution, swappable eviction policies, the Proxy pattern | [Throw out the page used least often](low-level-design/06-cache/exercise_solution.py) |

More problems are added as their videos come out.

## Run the code

You need Python 3 and nothing else. Download this repository, open a problem's folder in a terminal, then run:

```
python main.py
python -m unittest -v
```

On some computers the command is `python3`. The music player works a little differently: its [guide](low-level-design/00-oop-foundations/) says which file to run at each step, and its tests need one extra tool, pytest.

## Found a mistake?

Open an issue and say which file it is in.

## Licence

[MIT](LICENSE): use the code freely, and keep the copyright note.
