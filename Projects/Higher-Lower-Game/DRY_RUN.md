# Higher-Lower Game - Code Execution & Dry Run Walkthrough

This document contains a line-by-line visual dry run and variable state trace of `main.py`.

---

## 1. Line-by-Line Code Breakdown

| Line(s) | Code Snippet | Purpose & Execution Details |
| :---: | :--- | :--- |
| **1** | `import random` | Loads Python's built-in `random` module, needed for `random.choice()` to pick random profiles from `data`. |
| **3 - 26** | `logo = '''...'''` | Multi-line string holding the ASCII art banner for "HIGHER LOWER" displayed at game launch. |
| **27 - 32** | `logo_2 = '''...'''` | Multi-line string containing the "VS" ASCII divider between account A and account B. |
| **34** | `def ans_check(guess, a_followers, b_followers):` | Function definition taking player's guess (`'a'` or `'b'`) and the follower counts of both accounts. |
| **35 - 36** | `if a_followers > b_followers: return guess == 'a'` | If account A has more followers, returns `True` only if the user guessed `'a'`. Otherwise `False`. |
| **37 - 38** | `else: return guess == 'b'` | If account B has more followers (or equal), returns `True` only if the user guessed `'b'`. Otherwise `False`. |
| **41** | `def higher_lower_game(data):` | Main controller function encapsulating setup, game loop, round transitions, and score handling. |
| **42** | `print(logo)` | Outputs the main ASCII banner to standard output. |
| **43** | `score = 0` | Initializes user score counter to 0 at the start of a new match. |
| **44** | `game_continue = True` | Boolean flag controlling the primary gameplay `while` loop. |
| **45** | `account_a = random.choice(data)` | Selects a random dictionary element from `data` list as the first contestant (A). |
| **46** | `account_b = random.choice(data)` | Selects a random dictionary element from `data` list as the second contestant (B). |
| **47 - 48** | `while account_a == account_b: account_b = random.choice(data)` | Duplicate guard: ensures account B is never identical to account A before starting round 1. |
| **51** | `while game_continue:` | Main game loop that keeps running rounds until the player makes a wrong guess. |
| **52** | `print("Compare A:", formate_data(account_a))` | Formats and displays profile details (name, description, country) for Account A. |
| **53** | `print(logo_2)` | Prints the "VS" ASCII divider between options. |
| **54** | `print("Against B:", formate_data(account_b))` | Formats and displays profile details for Account B. |
| **56** | `guess = input(...).lower()` | Prompts user to choose `'A'` or `'B'`, converting input string to lowercase. |
| **57 - 58** | `while guess != 'a' and guess != 'b': guess = input(...).lower()` | Input validation loop: reprompts user until a valid `'a'` or `'b'` string is provided. |
| **60** | `is_correct = ans_check(guess, account_a["follower_count"], account_b["follower_count"])` | Calls comparison helper passing follower counts extracted via dictionary keys. Stores boolean result. |
| **63** | `if is_correct:` | Evaluates branch condition based on correctness of player's guess. |
| **64** | `score += 1` | Increments score counter by 1 on correct guess. |
| **65** | `print(f"You are right, Your current score is: {score}")` | Gives positive feedback with updated running score. |
| **66** | `account_a = account_b` | Key game mechanic: Account B becomes Account A for the next round. |
| **67** | `account_b = random.choice(data)` | Picks a fresh random opponent from `data` to become the new Account B. |
| **68 - 69** | `while account_a == account_b: account_b = random.choice(data)` | Ensures newly generated Account B is distinct from the newly shifted Account A. |
| **70 - 72** | `else: print(...); game_continue = False` | Handles wrong guess: shows final score message and sets `game_continue = False` to break out of the loop. |
| **74** | `def formate_data(account):` | Helper function to unpack dictionary values and return a clean readable string. |
| **75 - 77** | `name = account["name"]; ...` | Extracts individual key-value pairs (`name`, `description`, `country`). |
| **79** | `return f"{name}, {description}, {country}"` | Returns formatted comma-separated summary string. |
| **81 - 92** | `data = [ ... ]` | List of 10 celebrity dictionaries containing name, follower count (in millions), bio, and country. |
| **93** | `higher_lower_game(data)` | Execution entry point: launches the game passing the profile dataset. |

---

## 2. Visual Memory & State Trace (Step-by-Step Dry Run)

Below is a complete simulation of a 3-round game session with step-by-step state changes.

### Initial Dataset Overview
- **Ronaldo**: 600M (`follower_count: 600`)
- **Messi**: 500M (`follower_count: 500`)
- **Selena Gomez**: 420M (`follower_count: 420`)
- **Kylie Jenner**: 395M (`follower_count: 395`)
- **Virat Kohli**: 270M (`follower_count: 270`)

---

### Step 0: Program Launch & Setup

```text
Lines Executed: 81-92 -> 93 -> 41-48
```

1. `data` list loaded in heap with 10 records.
2. `higher_lower_game(data)` invoked.
3. Banner printed (`print(logo)`).
4. `score = 0`
5. `game_continue = True`
6. `account_a` selected randomly -> **Cristiano Ronaldo** (600M)
7. `account_b` selected randomly -> **Lionel Messi** (500M)
8. `account_a == account_b` is `False`, while loop skipped.

#### Memory State:
```
+----------------+-------------------------------------+
| Variable       | Current Value                       |
+----------------+-------------------------------------+
| score          | 0                                   |
| game_continue  | True                                |
| account_a      | Cristiano Ronaldo (600M)            |
| account_b      | Lionel Messi (500M)                 |
+----------------+-------------------------------------+
```

---

### Round 1: Ronaldo (600M) vs Messi (500M)

#### 1. Display Screen (Lines 52-54):
```text
Compare A: Cristiano Ronaldo, a footballer, Portugal
 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____/  
Against B: Lionel Messi, a footballer, Argentina
```

#### 2. User Input & Validation (Lines 56-58):
- User types: `"A"`
- Line 56: `guess = "A".lower()` -> `"a"`
- Line 57: `guess != 'a' and guess != 'b'` -> `False` (Validation passes, no retry needed)

#### 3. Answer Checking (Line 60):
- Function called: `ans_check('a', 600, 500)`
- Condition: `600 > 500` -> `True`
- Return: `guess == 'a'` -> `'a' == 'a'` -> `True`
- Result: `is_correct = True`

#### 4. Round Outcome & State Shift (Lines 63-69):
- `score += 1` -> `score = 1`
- Terminal output: `You are right, Your current score is: 1`
- Shift: `account_a = account_b` -> `account_a` becomes **Lionel Messi** (500M)
- Re-roll: `account_b = random.choice(data)` -> picked **Virat Kohli** (270M)
- Duplicate check: `Messi == Kohli` is `False`. Loop ends.

#### Updated Memory State:
```
+----------------+-------------------------------------+
| Variable       | Value After Round 1                 |
+----------------+-------------------------------------+
| score          | 1                                   |
| game_continue  | True                                |
| account_a      | Lionel Messi (500M)                 |
| account_b      | Virat Kohli (270M)                  |
| guess          | 'a'                                 |
| is_correct     | True                                |
+----------------+-------------------------------------+
```

---

### Round 2: Messi (500M) vs Kohli (270M)

#### 1. Display Screen (Lines 52-54):
```text
Compare A: Lionel Messi, a footballer, Argentina
[VS LOGO]
Against B: Virat Kohli, a cricketer, India
```

#### 2. User Input & Validation (Lines 56-58):
- User types: `"x"` (accidental typo)
- Line 57: `"x" != 'a' and "x" != 'b'` is `True`
- Line 58: Prompts `Invalid option, Please Type 'A', or Type 'B': `
- User types: `"B"` -> `guess = "b"`
- Line 57 re-check: `"b" != 'a' and "b" != 'b'` is `False` -> loop exits.

#### 3. Answer Checking (Line 60):
- Function called: `ans_check('b', 500, 270)`
- Condition: `500 > 270` -> `True`
- Return: `guess == 'a'` -> `'b' == 'a'` -> `False`
- Result: `is_correct = False`

#### 4. Round Outcome & Game Over (Lines 70-72):
- `if is_correct:` evaluates to `False`. Execution jumps to `else:` branch.
- Line 71: `print(f"Sorry, that's wrong. Final score {score}")`
- Terminal output: `Sorry, that's wrong. Final score 1`
- Line 72: `game_continue = False`

#### 5. Exit Loop:
- Control returns to Line 51: `while game_continue:`
- `game_continue` is now `False`. The loop terminates.
- Script execution finishes cleanly.

#### Final Memory State:
```
+----------------+-------------------------------------+
| Variable       | Value At Termination                |
+----------------+-------------------------------------+
| score          | 1                                   |
| game_continue  | False                               |
| account_a      | Lionel Messi (500M)                 |
| account_b      | Virat Kohli (270M)                  |
| guess          | 'b'                                 |
| is_correct     | False                               |
+----------------+-------------------------------------+
```

---

## 3. Key Logic Mechanics Summary

1. **Cascade Shift Mechanic (`account_a = account_b`)**:
   Instead of picking two new random people every time, the previous "B" contestant slides into the "A" slot. This gives the game continuity and tests if the player remembers the follower scale.

2. **Collision Prevention (`while account_a == account_b`)**:
   Guarantees that a contestant never faces themselves, preventing impossible comparison states.

3. **Input Sanitization**:
   Handles uppercase/lowercase variations with `.lower()` and rejects invalid inputs with a `while` loop before proceeding to comparison logic.
