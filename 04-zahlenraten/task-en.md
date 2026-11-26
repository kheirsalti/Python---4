# Guess the number

Yesterday, your game ended after one guess. Today, it should keep running until the correct number is found.

## Task

Create `zahlenraten.py` yourself in this exercise directory and write the game again.

- Choose a secret number between 1 and 20. It stays the same throughout the game.
- Welcome the player and show the number range without revealing the secret number.
- Ask for a guess. Depending on the comparison, print `Zu klein!` (too low), `Zu groß!` (too high) or `Richtig geraten!` (correct).
- After a guess that is too low or too high, ask again. Use a `while` loop for the repetition.
- Once the number has been found, the game ends.

## Test your game

Set the secret number to `13` for testing. Enter these guesses one after another in the same game:

| Guess | Response | Afterwards |
| --- | --- | --- |
| `8` | `Zu klein!` | Ask for another guess |
| `17` | `Zu groß!` | Ask for another guess |
| `13` | `Richtig geraten!` | End the game |

Also restart the game and guess `13` immediately. It should end after the success message in this case too.

## Done when

- lower, higher and equal guesses produce the appropriate response
- several guesses are possible within the same game
- the game ends when the number is found

## Bonus: Count attempts

Count the guesses and print the number of attempts after the correct guess. Include the correct guess: `8`, `17`, `13` means three attempts.

If you already used a random secret number yesterday, you can use that idea here too. The secret number is chosen only once per game.
