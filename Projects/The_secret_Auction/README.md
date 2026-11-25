# 🏛️ The Secret Auction

A Python-based **secret auction system** where multiple bidders can place bids privately in turns. After all bids are submitted, the program announces the **highest bidder** as the winner.

---

## 📋 Table of Contents

- [About the Project](#about-the-project)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Features](#features)
- [Getting Started](#getting-started)
- [Usage Example](#usage-example)
- [Known Bugs](#known-bugs)
- [Documentation](#documentation)

---

## 📖 About the Project

The Secret Auction simulates a **blind auction** — each bidder enters their name and bid privately (screen clears between turns), so no one sees the others' bids. Once all bidders are done, the system announces the winner with the highest bid.

---

## 📁 Project Structure

```
The_secret_Auction/
│
├── main.py                  ← Entry point — controls the auction loop
├── ascii_art.py             ← ASCII art logo displayed at start of each turn
├── utility_functions.py     ← Helper functions: validation + winner logic
├── DOCUMENTATION.md         ← Full documentation (use cases, pseudocode, dry run, flowcharts)
└── README.md                ← This file
```

---

## ⚙️ How It Works

1. Program starts and shows the ASCII art logo
2. Each bidder enters their **name** and **bid amount** privately
3. After each bid, the program asks: *"Are there any other bidders?"*
   - `yes` → screen clears, next bidder goes
   - `no` → bidding ends
4. Program finds the **highest bid** and announces the winner

---

## ✨ Features

- 🔒 **Secret bidding** — screen clears between each bidder's turn
- ✅ **Input validation** — rejects non-numeric bids and invalid yes/no responses
- 🏆 **Auto winner detection** — scans all bids and finds the maximum
- 🖥️ **ASCII art UI** — visual banner displayed each round

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed

### Run the Program

```bash
cd The_secret_Auction
python main.py
```

---

## 🎮 Usage Example

```
What is your name? : Alice
What is your bid? :$1500
Are there any other bidders? Type 'yes' or 'no': yes

[Screen clears]

What is your name? : Bob
What is your bid? :$2000
Are there any other bidders? Type 'yes' or 'no': no

The winner of the auction is Bob with the bid value of $2000.0
```

---

## ⚠️ Known Bugs

| Bug | Location | Line | Description | Fix |
|-----|----------|------|-------------|-----|
| Winner name not shown | `utility_functions.py` | 34 | `winner = highest_bid` should be `winner = bidder` | Change `winner = highest_bid` → `winner = bidder` |

---

## 📄 Documentation

For detailed use cases, pseudocode, dry run examples, and flowcharts, see:

👉 [`DOCUMENTATION.md`](./DOCUMENTATION.md)

---

## 🛠️ Built With

- **Python 3** — Core language
- **os module** — For `cls` screen clearing

---

*Made with ❤️ by Rohit Kumar*
