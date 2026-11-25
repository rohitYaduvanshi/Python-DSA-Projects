# 🃏 Python Blackjack CLI Game

[![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg?style=for-the-badge&logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)
[![GitHub Profile](https://img.shields.io/badge/Developer-Rohit%20Yaduvanshi-orange?style=for-the-badge&logo=github)](https://github.com/rohitYaduvanshi)

An interactive, terminal-based **Blackjack (21) Game** built with Python. Features full casino rules including Natural Blackjack detection, dynamic Ace (11 or 1) value adjustment, automated dealer strategy (stands on 17+), interactive replay loops, and retro ASCII art.

Includes a **complete line-by-line Dry Run and Flowchart guide in Hinglish** ([`FLOWCHART_AND_DRY_RUN.md`](./FLOWCHART_AND_DRY_RUN.md)).

---

## 🎨 ASCII Art Banner

```
.------.            _     _            _    _            _
|A_  _ |.          | |   | |          | |  (_)          | |
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   <
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
      |  \/ K|                            _/ |
      `------'                           |__/
```

---

## 📖 Game Rules & Strategy

1. **The Deck**:
   - Number cards `2` through `10` retain their face value.
   - Face cards (`Jack`, `Queen`, `King`) are worth `10` points each.
   - **Ace** is dynamically worth **11** or **1**:
     - It starts with a value of `11`.
     - If the player's total exceeds `21`, the Ace automatically transforms into `1` to prevent a bust.
2. **Objective**:
   - Build a hand total closer to `21` than the dealer's hand without exceeding `21` (busting).
3. **Natural Blackjack**:
   - A starting 2-card hand of an Ace (`11`) and a 10-value card equals `21`. This is represented by sentinel score `0` and beats standard 21.
4. **Dealer Strategy**:
   - The dealer reveals only their first card during the player's turn.
   - The dealer must hit until their total score reaches **17 or higher**.

---

## 📊 Game Logic Flowchart

```mermaid
flowchart TD
    Start([Start Game]) --> DealCards[Deal 2 Cards to Player & Dealer]
    DealCards --> CheckNatural{Any Natural Blackjack?}
    CheckNatural -- Yes --> EndRound[Determine Winner]
    CheckNatural -- No --> PlayerTurn{Player Score < 21?}
    
    PlayerTurn -- Hit ('y') --> DealPlayer[Draw New Card for Player]
    DealPlayer --> AceCheck{Total > 21 & has Ace 11?}
    AceCheck -- Yes --> ConvertAce[Convert Ace to 1]
    ConvertAce --> PlayerBustCheck{Total > 21?}
    AceCheck -- No --> PlayerBustCheck
    
    PlayerBustCheck -- Yes (Bust) --> EndRound
    PlayerBustCheck -- No --> PlayerTurn
    
    PlayerTurn -- Pass ('n') --> DealerTurn{Dealer Score < 17 & not 0?}
    DealerTurn -- Yes --> DealDealer[Dealer Draws Card]
    DealDealer --> DealerTurn
    DealerTurn -- No --> CompareHands[Compare Scores]
    CompareHands --> EndRound
    EndRound --> PlayAgain{Play Again? 'y' or 'n'}
```

> 💡 **For a comprehensive line-by-line explanation and dry run tracing in Hinglish, read [FLOWCHART_AND_DRY_RUN.md](./FLOWCHART_AND_DRY_RUN.md).**

---

## 🚀 How to Run the Project

### Prerequisites
- Python 3.8 or higher installed on your computer.

### Step 1: Clone the Repository
```bash
git clone https://github.com/rohitYaduvanshi/Blackjack-Python-Game.git
cd Blackjack-Python-Game
```

### Step 2: Run the Game
```bash
python project.py
```

---

## 🎮 Sample Gameplay

```text
Do you want to play a game of Blackjack? Type 'y' or 'n' : y

.------.            _     _            _    _            _
|A_  _ |.          | |   | |          | |  (_)          | |
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   <
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
      |  \/ K|                            _/ |
      `------'                           |__/

Your cards: [10, 8], Current score: 18
Computer's first card: 7
Type 'y' to get another card, type 'n' to pass: n

Your final hand: [10, 8], final score: 18
Computer's final hand: [7, 10], final score 17
You win :)

Do you want to play a game of Blackjack? Type 'y' or 'n' :
```

---

## 📂 Project Structure

```bash
Blackjack/
├── project.py                 # Main working Blackjack game application
├── BlackJack_art.py           # Standalone ASCII logo module
├── main.py                    # Modular development script
├── FLOWCHART_AND_DRY_RUN.md   # Complete Flowchart + Line-by-Line Dry Run (Hinglish)
├── README.md                  # Project documentation & overview
└── .gitignore                 # Standard Python ignore rules
```

---

## 🏆 Scoring & Outcomes

| Player Score | Dealer Score | Outcome Message |
|:---:|:---:|:---|
| Equal | Equal | `Draw` |
| `0` (Blackjack) | Any | `You won with a Blackjack :)` |
| Any | `0` (Blackjack) | `Lose, Opponent has Blackjack :(` |
| `> 21` (Bust) | Any | `You went over, You lose :(` |
| `<= 21` | `> 21` (Bust) | `Opponent went over, You won :)` |
| Higher | Lower | `You win :)` |
| Lower | Higher | `You lose :(` |

---

## 👨‍💻 Author

Developed with ❤️ by **[Rohit Yaduvanshi](https://github.com/rohitYaduvanshi)**.

⭐ If you liked this project, don't forget to star the repository!
