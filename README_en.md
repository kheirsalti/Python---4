# Daily exercises – Loops

[Deutsch](README.md)

Work through the exercises in this order. Start with `for` loops, then use `while` to repeat input prompts.

1. **Numbers in a loop:** Print numbers, calculate products and sums, and count matches. [Deutsch](01-zahlen-im-loop/task-de.md) · [English](01-zahlen-im-loop/task-en.md)
2. **Counting letters:** Go through a text and count letters using several counters. [Deutsch](02-buchstaben-zaehlen/task-de.md) · [English](02-buchstaben-zaehlen/task-en.md)
3. **FizzBuzz:** Combine a `for` loop with modulo and decisions. [Deutsch](03-fizzbuzz/task-de.md) · [English](03-fizzbuzz/task-en.md)
4. **Guess the number:** Keep guessing until the correct number is found. [Deutsch](04-zahlenraten/task-de.md) · [English](04-zahlenraten/task-en.md)
5. **Mini kiosk:** Program a repeating menu and a running total. [Deutsch](while-kiosk/README.md) · [English](while-kiosk/README_en.md)

Work in the Python files in each exercise directory. Create `zahlenraten.py` yourself for exercise 4 and `kiosk.py` for exercise 5.

To test a program, open a WSL terminal in its exercise directory and run `python3 <filename>.py`. Replace `<filename>` with the name of your file.

## Things to remember today

- The upper limit of `range()` is not included in the sequence.
- Create counters, sums and products before the loop if their values need to carry over between iterations.
- Pay attention to which outputs belong inside the loop and which belong after it.
- The [unterricht](unterricht/README_en.md) directory contains the live-coding examples.

## Workflow

Open the WSL terminal and replace `<repository-URL>` with the URL of your GitHub repository:

```bash
git clone <repository-URL> ILP-23
cd ILP-23
git switch solution
code .
```

The `solution` branch is already prepared. Complete your exercises there in VS Code and test your programs in the WSL terminal.

When you have finished, save your files and push the results from the repository directory to the `solution` branch:

```bash
git add .
git commit -m "Tagesaufgabe"
git push -u origin solution
```
