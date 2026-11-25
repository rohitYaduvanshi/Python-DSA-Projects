# 📄 The Secret Auction — Complete Documentation

> **Project:** The Secret Auction  
> **Language:** Python 3  
> **Author:** Rohit Kumar  
> **Files:** `main.py`, `ascii_art.py`, `utility_functions.py`

---

## 📁 Project Structure

```
The_secret_Auction/
│
├── main.py                  ← Entry point / main driver
├── ascii_art.py             ← Logo / ASCII banner
├── utility_functions.py     ← Helper functions (validation, winner logic)
├── DOCUMENTATION.md         ← This file (use cases, pseudocode, dry run, flowcharts)
└── README.md                ← Project overview
```

---

## 📌 Use Cases

| # | Use Case | Actor | Description |
|---|----------|-------|-------------|
| UC-1 | **Single Bidder Auction** | 1 user | Only one person bids; they win by default |
| UC-2 | **Multiple Bidders** | 2+ users | Multiple users enter bids secretly; highest wins |
| UC-3 | **Invalid Bid Entry** | Any user | User enters non-numeric bid; system re-prompts |
| UC-4 | **Invalid "More Bidders?" Response** | Any user | User types something other than yes/no; system re-prompts |
| UC-5 | **Tie Bids (Same Amount)** | 2+ users | Two users enter same highest amount — last stored dict entry wins |

---

## 📦 All Source Code

### ascii_art.py

```python
logo = '''
  _______ _             _____ _ _            _                        _   _             
 |__   __| |           / ____(_) |          | |       /\             | | (_)            
    | |  | |__   ___  | (___  _| | ___ _ __ | |_     /  \  _   _  ___| |_ _  ___  _ __  
    | |  | '_ \ / _ \  \___ \| | |/ _ \ '_ \| __|   / /\ \| | | |/ __| __| |/ _ \| '_ \ 
    | |  | | | |  __/  ____) | | |  __/ | | | |_   / ____ \ |_| | (__| |_| | (_) | | | |
    |_|  |_| |_|\___| |_____/|_|_|\___|_| |_|\__| /_/    \_\__,_|\___|\___|_|\___/|_| |_|                                                                                        
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''
```

**Purpose:** Sirf ek `logo` string variable hai jo terminal pe auction ka ASCII art banner print karta hai.

---

### utility_functions.py

```python
import os

# Clears the terminal screen
def clear_screen():
    os.system('cls')

# Validates whether bid amount can be converted to float
def is_bid_value_valid(bid_amount):
    try:
        float(bid_amount)
        return True
    except ValueError:
        print("\nKindly enter a valid number.\n")
        return False

# Checks if user response to "any other bidders?" is valid
def is_input_valid(are_there_any_bidders):
    if are_there_any_bidders not in ["yes", "no"]:
        return False
    return True

# Finds and prints the highest bidder
def print_winner(bidder_dictionary):
    winner = ""
    highest_bid = float("-inf")  # Start with negative infinity
    for bidder in bidder_dictionary:
        bid_value = bidder_dictionary[bidder]
        if bid_value > highest_bid:
            highest_bid = bid_value
            winner = highest_bid   # BUG: should be winner = bidder
    print(f"\nThe winner of the auction is {winner} with the bid value of ${highest_bid}")
```

> **BUG FOUND** in `print_winner()`:
> Line `winner = highest_bid` should be `winner = bidder`.
> As a result, winner's NAME is never stored — only the bid amount is printed twice.
> **Fix:** Change `winner = highest_bid` to `winner = bidder`

---

### main.py

```python
from ascii_art import logo
from utility_functions import *

bids_dictionary = {}
is_bidding_over = False

while not is_bidding_over:
    clear_screen()
    print(logo)
    name = input("What is your name? : ")

    # Keep taking "bid" input unless a valid floating point number is entered
    bid = 0
    valid_bid = False
    while not valid_bid:
        bid = input("What is your bid? :$")
        valid_bid = is_bid_value_valid(bid)

    # Convert and store bid in dictionary
    bids_dictionary[name] = float(bid)

    # Keep asking for "any other bidders?" till a valid input is entered
    valid_input = False
    while not valid_input:
        any_other_bider = input("\nAre there any other bidders? Type 'yes' or 'no': ").lower()
        valid_input = is_input_valid(any_other_bider)
        if not valid_input:
            print("\nKindly enter a valid value!")
        elif valid_input and any_other_bider == "no":
            is_bidding_over = True

print_winner(bids_dictionary)
```

---

## 🧩 Pseudocode

```
PROGRAM Secret_Auction:

  INITIALIZE bids_dictionary = empty dict
  INITIALIZE is_bidding_over = FALSE

  REPEAT WHILE is_bidding_over is FALSE:

    CALL clear_screen()
    PRINT logo

    INPUT name from user

    INITIALIZE valid_bid = FALSE
    REPEAT WHILE valid_bid is FALSE:
      INPUT bid from user
      SET valid_bid = is_bid_value_valid(bid)

    STORE bids_dictionary[name] = float(bid)

    INITIALIZE valid_input = FALSE
    REPEAT WHILE valid_input is FALSE:
      INPUT any_other_bider from user (convert to lowercase)
      SET valid_input = is_input_valid(any_other_bider)
      IF valid_input is FALSE:
        PRINT "Kindly enter a valid value!"
      ELSE IF any_other_bider == "no":
        SET is_bidding_over = TRUE

  CALL print_winner(bids_dictionary)


FUNCTION is_bid_value_valid(bid_amount):
  TRY:
    CONVERT bid_amount TO float
    RETURN TRUE
  EXCEPT ValueError:
    PRINT "Kindly enter a valid number."
    RETURN FALSE

FUNCTION is_input_valid(are_there_any_bidders):
  IF are_there_any_bidders NOT IN ["yes", "no"]:
    RETURN FALSE
  RETURN TRUE

FUNCTION print_winner(bidder_dictionary):
  SET winner = ""
  SET highest_bid = -INFINITY
  FOR EACH bidder IN bidder_dictionary:
    bid_value = bidder_dictionary[bidder]
    IF bid_value > highest_bid:
      SET highest_bid = bid_value
      SET winner = bidder          [CORRECTED from original bug]
  PRINT "The winner is {winner} with bid ${highest_bid}"
```

---

## 🔄 Flowchart — Full Program Flow

```
[START]
   |
   v
Initialize bids_dictionary = {}
Initialize is_bidding_over = False
   |
   v
+-----------------------------+
| is_bidding_over == False?   |---NO---> [print_winner] ---> [END]
+-----------------------------+
   | YES
   v
Clear Screen, Print Logo
   |
   v
Input: name
   |
   v
+------------------------+
| valid_bid = False      |
| Input: bid             |<----+
| is_bid_value_valid(bid)|     |
|  - Yes --> continue    |     |
|  - No  --> re-prompt --+     |
+------------------------+
   |
   v
bids_dictionary[name] = float(bid)
   |
   v
+------------------------------+
| valid_input = False          |
| Input: any_other_bider       |<----+
| is_input_valid(input)?       |     |
|  - No  --> print error, loop-+     |
|  - Yes --> check value             |
|     "yes" --> back to top loop     |
|     "no"  --> is_bidding_over=True |
+------------------------------+
   |
   v
[Back to outer while loop check]


PRINT_WINNER FLOW:
[Start]
   |
   v
winner = ""
highest_bid = -infinity
   |
   v
For each bidder in dictionary:
   |
   v
  bid_value > highest_bid?
  - YES --> highest_bid = bid_value, winner = bidder
  - NO  --> skip
   |
   v
[After loop]
   |
   v
Print: "The winner is {winner} with bid ${highest_bid}"
   |
   v
[END]
```

---

## 🧪 Dry Run with Examples

### Scenario: 3 Bidders — Alice, Bob, Charlie

---

#### Step 1 — Alice Bids

| Action | Input/Value | Result |
|--------|-------------|--------|
| `name` | `"Alice"` | stored |
| `bid` (1st try) | `"1500"` | `float("1500")` = 1500.0 → Valid ✅ |
| `bids_dictionary` | — | `{"Alice": 1500.0}` |
| More bidders? | `"yes"` | `is_input_valid("yes")` → True, loop continues |

---

#### Step 2 — Bob Bids (with one invalid attempt)

| Action | Input/Value | Result |
|--------|-------------|--------|
| `name` | `"Bob"` | stored |
| `bid` (1st try) | `"two thousand"` | `float("two thousand")` → ValueError → Invalid ❌ → re-prompt |
| `bid` (2nd try) | `"2000"` | `float("2000")` = 2000.0 → Valid ✅ |
| `bids_dictionary` | — | `{"Alice": 1500.0, "Bob": 2000.0}` |
| More bidders? | `"yes"` | Valid, loop continues |

---

#### Step 3 — Charlie Bids (with invalid yes/no attempt)

| Action | Input/Value | Result |
|--------|-------------|--------|
| `name` | `"Charlie"` | stored |
| `bid` | `"1800"` | Valid ✅ |
| `bids_dictionary` | — | `{"Alice": 1500.0, "Bob": 2000.0, "Charlie": 1800.0}` |
| More bidders? (1st try) | `"maybe"` | `is_input_valid("maybe")` → False ❌ → re-prompt |
| More bidders? (2nd try) | `"no"` | Valid ✅ → `is_bidding_over = True` |

---

#### Step 4 — print_winner() Execution Trace

```
bidder_dictionary = {"Alice": 1500.0, "Bob": 2000.0, "Charlie": 1800.0}

winner = ""
highest_bid = -inf

--- Iteration 1 ---
bidder = "Alice"
bid_value = 1500.0
Is 1500.0 > -inf?  --> YES
  highest_bid = 1500.0
  winner = "Alice"

--- Iteration 2 ---
bidder = "Bob"
bid_value = 2000.0
Is 2000.0 > 1500.0? --> YES
  highest_bid = 2000.0
  winner = "Bob"

--- Iteration 3 ---
bidder = "Charlie"
bid_value = 1800.0
Is 1800.0 > 2000.0? --> NO
  (no update)

FINAL RESULT:
winner = "Bob"
highest_bid = 2000.0

OUTPUT:
"The winner of the auction is Bob with the bid value of $2000.0"
```

---

### Edge Case Dry Run — UC-3: Invalid Bid

```
Attempt 1:
  bid = "abc"
  is_bid_value_valid("abc")
    → float("abc") → ValueError
    → print "Kindly enter a valid number."
    → return False
  valid_bid = False → re-prompt

Attempt 2:
  bid = "500"
  is_bid_value_valid("500")
    → float("500") = 500.0
    → return True
  valid_bid = True → inner loop exits ✅
```

---

### Edge Case Dry Run — UC-4: Invalid yes/no Input

```
Attempt 1:
  any_other_bider = "MAYBE" → .lower() → "maybe"
  is_input_valid("maybe")
    → "maybe" not in ["yes", "no"] → True (condition met)
    → return False
  valid_input = False → print "Kindly enter a valid value!" → re-prompt

Attempt 2:
  any_other_bider = "YES" → .lower() → "yes"
  is_input_valid("yes")
    → "yes" in ["yes", "no"] → condition False
    → return True
  valid_input = True → inner loop exits ✅
  any_other_bider != "no" → is_bidding_over stays False → outer loop continues
```

---

### Edge Case Dry Run — UC-1: Single Bidder

```
bids_dictionary = {"Rahul": 5000.0}

print_winner({"Rahul": 5000.0}):
  winner = ""
  highest_bid = -inf

  Iteration 1:
    bidder = "Rahul"
    bid_value = 5000.0
    5000.0 > -inf → YES
    highest_bid = 5000.0
    winner = "Rahul"

OUTPUT:
"The winner of the auction is Rahul with the bid value of $5000.0"
```

---

## ⚠️ Bug Summary

| Bug # | File | Line | Issue | Fix |
|-------|------|------|-------|-----|
| B-1 | `utility_functions.py` | 34 | `winner = highest_bid` stores amount not name | Change to `winner = bidder` |

---

## 📊 Summary Table — All Functions

| Function | File | Input | Output | Purpose |
|----------|------|-------|--------|---------|
| `clear_screen()` | utility_functions.py | None | None | Clears terminal |
| `is_bid_value_valid(bid)` | utility_functions.py | string | bool | Checks if bid is a valid number |
| `is_input_valid(answer)` | utility_functions.py | string | bool | Checks if yes/no input is valid |
| `print_winner(dict)` | utility_functions.py | dict | None (prints) | Finds and prints winner |
