# Battle Layoffs: video code

Code and practice answers from the [Battle Layoffs](https://www.youtube.com/@BattleLayoffs) YouTube channel: system design, AI engineering and DSA for working engineers.

Each video with code has its own folder here, with a short guide and tests you can run.

## Low level design

Low level design means deciding which classes a program needs, what each one does, and how they talk to each other.

| # | Problem | What it teaches | Practice answer |
|---|---|---|---|
| 1 | [Parking lot](low-level-design/01-parking-lot/) | Finding classes, encapsulation, the Strategy pattern | [Free first 15 minutes](low-level-design/01-parking-lot/exercise_solution.py) |
| 2 | [File search](low-level-design/02-file-search/) | Abstraction, polymorphism, open/closed, the Composite and Builder patterns | [Flag suspicious files](low-level-design/02-file-search/exercise_solution.py) |
| 3 | [Parcel locker (Amazon Locker)](low-level-design/03-amazon-locker/) | Objects that change state, single responsibility, named errors, dependency injection | [Block the keypad after three wrong codes](low-level-design/03-amazon-locker/exercise_solution.py) |

More problems are added as their videos come out.

## Run the code

You need Python 3 and nothing else. Download this repository, open a problem's folder in a terminal, then run:

```
python main.py
python -m unittest -v
```

On some computers the command is `python3`.

## Found a mistake?

Open an issue and say which file it is in.

## Licence

[MIT](LICENSE): use the code freely, and keep the copyright note.
