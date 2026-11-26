# Counting letters

Use a `for` loop to count how often the letters `a`, `e` and `i` occur in a text entered by the user.

## Task

Work in `buchstaben_zaehlen.py`. The text input is already prepared.

- Convert the text to lowercase using `.lower()` **before counting**. Uppercase and lowercase letters should be counted together.
- Before the loop, create a separate counter for each of `a`, `e` and `i`, starting at `0`.
- Go through the text using a `for` loop and increase the matching counter whenever you find one of these letters.
- Print the three results with labels after the loop.

Use the loop and your counters to count the letters, without using `.count()`.

## Help

You can go through a string character by character. For each letter, consider which of your counters it belongs to.

## Test cases

Restart the program for each test.

| Input | Count a | Count e | Count i |
| --- | --- | --- | --- |
| `Ameise` | 1 | 2 | 1 |
| `AEI aei` | 2 | 2 | 2 |
| `Hallo Anna` | 3 | 0 | 0 |
| `Python` | 0 | 0 | 0 |
| Empty input: just press Enter | 0 | 0 | 0 |

## Done when

- you convert the text using `.lower()` before counting
- one `for` loop and three separate counters count the letters
- every test case produces the expected results
- each counter is printed once with a label after the loop
