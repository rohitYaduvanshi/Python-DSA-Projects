# Number Guessing Game (Python CLI)

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A command-line based number guessing game implemented in Python. The computer selects a random secret number between 1 and 100, and the player attempts to guess it within a limited number of attempts based on the selected difficulty level.

---

## Preview

```text
  _______               ___.                                                      .__                   ________                       
 \      \  __ __  _____\_ |__   ___________     ____  __ __   ____   ______ _____|__| ____    ____    /  _____/_____    _____   ____  
 /   |   \|  |  \/     \| __ \_/ __ \_  __ \   / ___\|  |  \_/ __ \ /  ___//  ___/  |/    \  / ___\  /   \  ___\__  \  /     \_/ __ \ 
/    |    \  |  /  Y Y  \ \_\ \  ___/|  | \/  / /_/  >  |  /\  ___/ \___ \ \___ \|  |   |  \/ /_/  > \    \_\  \/ __ \|  Y Y  \  ___/ 
\____|__  /____/|__|_|  /___  /\___  >__|     \___  /|____/  \___  >____  >____  >__|___|  /\___  /   \______  (____  /__|_|  /\___  >
        \/            \/    \/     \/        /_____/             \/     \/     \/        \//_____/           \/     \/      \/     \/ 
```

---

## Features

- **Random Number Generation**: Uses Python's `random.randint` to pick a number between 1 and 100.
- **Difficulty Modes**:
  - **Easy**: 10 attempts
  - **Hard**: 5 attempts
- **Directional Hints**: Gives feedback ("Too high" or "Too low") after every incorrect attempt.
- **Input Handling**: Handles difficulty casing using `.lower()` and provides a retry prompt on invalid input.
- **Win / Loss Detection**: Immediate loop break upon correct guess, with answer reveal if all attempts expire.

---

## Game Rules

| Difficulty | Attempts | Description |
| :--- | :---: | :--- |
| **Easy** | 10 | Standard mode suitable for testing binary search strategy. |
| **Hard** | 5 | Strict attempt limit requiring precise guesses. |

---

## Logic Flow

```mermaid
graph TD
    A([Start Game]) --> B[Display ASCII Logo & Welcome Message]
    B --> C[Generate Secret Number: randint 1 to 100]
    C --> D[Prompt User for Difficulty: 'easy' or 'hard']
    D --> E{Is Level Valid?}
    E -- No --> F[Prompt User Again for Valid Difficulty]
    F --> G{Difficulty?}
    E -- Yes --> G
    G -- Easy --> H[Attempts = 10]
    G -- Hard --> I[Attempts = 5]
    H --> J{Attempts > 0?}
    I --> J
    J -- No --> K[Print 'You ran out of attempts' + Reveal Secret Number]
    K --> Z([Game Over])
    J -- Yes --> L[Prompt User: 'Make a Guess bro']
    L --> M{guess == secret_num?}
    M -- Yes --> N[Print 'Oh wow! You guessed it' & Win]
    N --> Z
    M -- No --> O{guess > secret_num?}
    O -- Yes --> P[Print 'Too high' & 'Guess Again']
    O -- No --> Q[Print 'Too low' & 'Guess Again']
    P --> R[attempts = attempts - 1]
    Q --> R
    R --> J
```

---

## Code Breakdown (Line by Line)

| Line(s) | Code | Explanation |
| :---: | :--- | :--- |
| **1** | `import random` | Imports Python's built-in `random` module for generating pseudo-random numbers. |
| **3 - 10** | `logo = r"""..."""` | Raw multi-line string containing the ASCII banner for the game header. |
| **12** | `def play_game():` | Encapsulates the entire game logic inside a reusable function. |
| **13** | `print(logo)` | Outputs the ASCII banner to the terminal. |
| **14 - 15** | `print(...)` | Prints the welcome message and rules (number is between 1 and 100). |
| **16** | `secret_num = random.randint(1, 100)` | Generates an integer between 1 and 100 inclusive and stores it in `secret_num`. |
| **17** | `level = input(...).lower()` | Prompts user for difficulty ('easy' or 'hard') and normalizes input to lowercase. |
| **18 - 19** | `if level != 'easy' and level != 'hard': ...` | Fallback check for invalid input to allow re-entering the difficulty. |
| **22 - 25** | `if level == 'easy': attempts = 10 else: attempts = 5` | Sets total allowed guesses based on difficulty (10 for easy, 5 for hard). |
| **27** | `while attempts > 0:` | Main loop that runs as long as attempts remain. |
| **28** | `print(f"You have {attempts}...")` | Displays current attempts left before every guess. |
| **29** | `guess = int(input("Make a Guess bro: "))` | Reads user guess from stdin and casts it to an integer. |
| **30 - 32** | `if guess == secret_num: ... break` | Checks if guess is correct; if true, prints winning message and exits loop via `break`. |
| **33 - 35** | `elif guess > secret_num: ...` | If guess is greater than secret number, displays "Too high" and "Guess Again.". |
| **36 - 38** | `elif guess < secret_num: ...` | If guess is smaller than secret number, displays "Too low" and "Guess Again.". |
| **39** | `attempts -= 1` | Decrements available attempts by 1 after each round. |
| **40 - 41** | `else: ...` | While-else construct: triggers only when loop finishes without a `break` (attempts hit 0). |
| **43** | `play_game()` | Entry point: executes the function when script is run. |

---

## Dry Run Example

Suppose the generated random number is `secret_num = 68`.

### Initial Setup
- `secret_num` = 68
- Player chooses: `easy`
- `attempts` = 10

### Iteration Table

| Iteration | Attempts Left | Input Guess | Evaluation | Output Message | Next Attempts |
| :---: | :---: | :---: | :---: | :--- | :---: |
| 1 | 10 | 50 | 50 < 68 | "Too low" / "Guess Again." | 9 |
| 2 | 9 | 80 | 80 > 68 | "Too high" / "Guess Again." | 8 |
| 3 | 8 | 65 | 65 < 68 | "Too low" / "Guess Again." | 7 |
| 4 | 7 | 72 | 72 > 68 | "Too high" / "Guess Again." | 6 |
| 5 | 6 | 68 | 68 == 68 | "Oh wow! You guessed it, Answer was 68:)" | Loop breaks |

Since `break` was triggered, the `else` block does not execute.

---

## How to Run

### Requirements
- Python 3.8+

### Execution

```bash
git clone https://github.com/rohitYaduvanshi/Number_Guessing.git
cd Number_Guessing
python main.py
```

---

## Project Structure

```plaintext
Number_Guessing/
├── main.py          # Game script
├── .gitignore       # Git ignore specifications
└── README.md        # Documentation
```

---

## Author

**Rohit Kumar**
- GitHub: [@rohitYaduvanshi](https://github.com/rohitYaduvanshi)
