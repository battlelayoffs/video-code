# File search: low level design

Design a file search one step at a time: start with plain ifs, then change it when the rules need grouping.

## Practice problem

Flag suspicious files. There are three rules:

1. The name ends in `.exe`, which means the file is a program.
2. It is over 100 MB.
3. Its name has the word `free` in it.

One match is okay. **Two or more, and the file is suspicious.**

The catch: you can't edit any class that is already written.

**Hint:** your new class is a filter too, and it can hold other filters.

Try it first, then open the answer: [exercise_solution.py](exercise_solution.py).

## Files, in the order of the video

| File | What it shows |
|---|---|
| [sample.py](sample.py) | The folder used in every example: seven files in five folders |
| [step4_simple.py](step4_simple.py) | The simplest version that works, with no patterns |
| [step4_main.py](step4_main.py) | Creating the files and folders, then the first search |
| [step5_name.py](step5_name.py) | Search by name, using one more `if` |
| [step5_list.py](step5_list.py) | A list of extensions: an easy way to fit in an OR |
| [step5_flag.py](step5_flag.py) | A "match any" switch: it finds 4 files or 6, and we wanted 5 |
| [step6_filter.py](step6_filter.py) | Each rule becomes a filter, and a filter can hold other filters. It still has the empty AND bug |
| [file_search.py](file_search.py) | **The final design**, with the Composite and Builder patterns |
| [main.py](main.py) | The final design running |
| [exercise_solution.py](exercise_solution.py) | The practice answer |
| [test_file_search.py](test_file_search.py) | Tests for all of the above |

## Run it

From this folder:

```
python main.py
python -m unittest -v
```

`main.py` prints `['report.pdf', 'contract.docx', 'Scan.PDF']`: the PDFs and Word files over 10 MB, without the drafts.

## Good to know

- **Odd inputs.** `LargerThanFilter(-1)` and `NameContainsFilter("")` match every file. A stricter version would refuse them, as the empty AND and OR do.
- **Shortcuts that loop.** Our folders have none. If yours do, remember `id(folder)` for each folder you open: a `Folder` holds a list, so Python won't put it in a set.
- **Linux `find` counts differently.** `find -size +10M` uses 1,048,576 bytes for each M. Our `MB` is 1,000,000.
