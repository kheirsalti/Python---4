# Numbers in a loop

Practise `for` and `range()`. Work in `zahlen_im_loop.py` and complete the parts one after another. Keep the results of the previous parts in your program.

## 1. Print numbers

Use a `for` loop to print all numbers from 1 up to and including 20, each on its own line. Then print `Fertig!` (done) once.

## 2. Multiply numbers

Use another `for` loop to multiply all numbers from 1 up to and including 20 together (`1 * 2 * 3 * ... * 20`). Print the result with a label after the loop.

## 3. Count and add divisible numbers

Go through the numbers from 1 up to and including 20 again. This time, only consider numbers that are divisible by 4 without a remainder:

- Count how many of these numbers there are.
- Calculate their sum.
- Print the count and sum with labels after the loop.

Calculate the results using loops, without hardcoding them or using `sum()`.

## Help

- The upper limit of `range()` is not included.
- Create the variables for the product, sum and counter before the relevant loop.
- When multiplying, consider the starting value your product needs. What would happen if you started at `0`?
- Modulo `%` gives the remainder of a division. For example, `18 % 6` returns `0`.

## Test your program

| Part | Expected result |
| --- | --- |
| 1 | Numbers 1 to 20, then `Fertig!` once |
| 2 | Product: `2432902008176640000` |
| 3 | Count: `5`, sum: `60` |

## Done when

- all three parts work using `for` loops
- 20 is included in every number range
- the calculated results match the test values
- each summary appears after its loop
