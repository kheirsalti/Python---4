# FizzBuzz

FizzBuzz is a well-known programming puzzle that has also been used as a simple task in job interviews. 

Here, you combine a `for` loop with modulo and `if/elif/else`.

## Task

Work in `fizzbuzz.py`. Use a `for` loop to go through the numbers from 1 up to and including 100. Print exactly one line for each number:

- If the number is divisible by **both 3 and 5**, print `FizzBuzz`.
- If it is divisible only by **3**, print `Fizz`.
- If it is divisible only by **5**, print `Buzz`.
- Otherwise, print the number itself.

## Help

- Use `%` to check whether a division leaves a remainder.
- A number such as `15` matches several checks. Consider which condition needs to be checked first.
- Use `and` to combine two conditions where needed.

## Test your program

The output starts like this:

```text
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

Also check: `30` produces `FizzBuzz`, `98` produces the number `98`, `99` produces `Fizz` and `100` produces `Buzz`.

## Done when

- the loop goes through the numbers from 1 up to and including 100
- there are exactly 100 result lines in total
- exactly one of the four possibilities is printed for each number
- common multiples of 3 and 5 appear as `FizzBuzz`
