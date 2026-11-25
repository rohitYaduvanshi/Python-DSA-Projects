# Higher-Lower Game (Python CLI)

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A command-line based trivia game built in Python where players test their knowledge of social media popularity. Two public figures or celebrities are presented, and the player has to guess who has a higher follower count.

Each correct answer earns 1 point and shifts the second profile to position A, introducing a new challenger in position B. The game ends on the first wrong guess.

---

## Preview

```text
          _       _     _          _              _       _    _            _      
        / /\    / /\  /\ \       /\ \           / /\    / /\ /\ \         /\ \    
       / / /   / / /  \ \ \     /  \ \         / / /   / / //  \ \       /  \ \   
      / /_/   / / /   /\ \_\   / /\ \_\       / /_/   / / // /\ \ \     / /\ \ \  
     / /\ \__/ / /   / /\/_/  / / /\/_/      / /\ \__/ / // / /\ \_\   / / /\ \_\ 
    / /\ \___\/ /   / / /    / / / ______   / /\ \___\/ // /_/_ \/_/  / / /_/ / / 
   / / /\/___/ /   / / /    / / / /\_____\ / / /\/___/ // /____/\    / / /__\/ /  
  / / /   / / /   / / /    / / /  \/____ // / /   / / // /\____\/   / / /_____/   
 / / /   / / /___/ / /__  / / /_____/ / // / /   / / // / /______  / / /\ \ \     
/ / /   / / //\__\/_/___\/ / /______\/ // / /   / / // / /_______\/ / /  \ \ \    
\/_/    \/_/ \/_________/\/___________/ \/_/    \/_/ \/__________/\/_/    \_\/    
         _             _            _             _            _                  
        _\ \          /\ \         / /\      _   /\ \         /\ \                
       /\__ \        /  \ \       / / /    / /\ /  \ \       /  \ \               
      / /_ \_\      / /\ \ \     / / /    / / // /\ \ \     / /\ \ \              
     / / /\/_/     / / /\ \ \   / / /_   / / // / /\ \_\   / / /\ \_\             
    / / /         / / /  \ \_\ / /_//_/\/ / // /_/_ \/_/  / / /_/ / /             
   / / /         / / /   / / // _______/\/ // /____/\    / / /__\/ /              
  / / / ____    / / /   / / // /  \____\  // /\____\/   / / /_____/               
 / /_/_/ ___/\ / / /___/ / //_/ /\ \ /\ \// / /______  / / /\ \ \                 
/_______/\__\// / /____\/ / \_\//_/ /_/ // / /_______\/ / /  \ \ \                
\_______\/    \/_________/      \_\/\_\/ \/__________/\/_/    \_\/                
```

---

## Features

- **Dynamic Comparisons**: Pulls random profiles from a curated dataset of public figures.
- **Continuous Streak**: Successful guesses shift Account B to Account A and pick a new challenger for continuous gameplay.
- **Duplicate Prevention**: Built-in verification loop ensures both accounts being compared are never identical.
- **Input Validation**: Automatically handles casing (`A` or `a`) and prompts the user repeatedly until a valid option is entered.
- **Real-time Scoring**: Tracks current score throughout the session and displays final score upon loss.

---

## Flowchart

```mermaid
flowchart TD
    Start([Start Game]) --> LoadData[Load Celebrity Dataset]
    LoadData --> PrintBanner[Display ASCII Logo]
    PrintBanner --> InitVars[score = 0<br/>game_continue = True]
    InitVars --> PickA[Pick Account A randomly from data]
    PickA --> PickB[Pick Account B randomly from data]
    PickB --> CheckDupInitial{Account A == Account B?}
    CheckDupInitial -- Yes --> RePickB[Pick Account B again]
    RePickB --> CheckDupInitial
    CheckDupInitial -- No --> DisplayMatch[Display Account A vs Account B]
    
    DisplayMatch --> GetGuess[/Prompt User: Who has more followers? 'A' or 'B'/]
    GetGuess --> ValidateGuess{Is guess 'a' or 'b'?}
    ValidateGuess -- No --> RePrompt[/Prompt: Invalid option, Please Type 'A' or 'B'/]
    RePrompt --> ValidateGuess
    
    ValidateGuess -- Yes --> CheckAnswer{Is player guess correct?<br/>ans_check}
    
    CheckAnswer -- Yes --> IncrementScore[score += 1<br/>Print current score]
    IncrementScore --> ShiftAccounts[account_a = account_b<br/>account_b = random choice]
    ShiftAccounts --> CheckDupRound{Account A == Account B?}
    CheckDupRound -- Yes --> RePickRoundB[Pick Account B again]
    RePickRoundB --> CheckDupRound
    CheckDupRound -- No --> DisplayMatch
    
    CheckAnswer -- No --> GameOver[Print: Sorry that's wrong<br/>Display Final Score]
    GameOver --> End([End Game])
```

---

## Game Rules

1. Two profiles (Account A and Account B) are displayed with their name, occupation/description, and country.
2. Follower counts are hidden from the terminal display.
3. Type `'A'` if you think Account A has more followers, or `'B'` if you think Account B has more followers.
4. If your guess is correct:
   - Your score increases by 1.
   - Account B moves to position A.
   - A new random challenger is selected for position B.
5. If your guess is incorrect, the game ends immediately and your final score is shown.

---

## Dataset Reference

The game includes sample data for quick CLI play:

| Name | Role | Country | Follower Count (M) |
| :--- | :--- | :--- | :---: |
| Cristiano Ronaldo | Footballer | Portugal | 600M |
| Lionel Messi | Footballer | Argentina | 500M |
| Selena Gomez | Musician & Actress | USA | 420M |
| Kylie Jenner | Businesswoman | USA | 395M |
| Dwayne Johnson | Actor | USA | 390M |
| Ariana Grande | Musician | USA | 375M |
| Taylor Swift | Musician | USA | 280M |
| Virat Kohli | Cricketer | India | 270M |
| Neymar | Footballer | Brazil | 220M |
| Priyanka Chopra | Actress | India | 92M |

---

## Project Structure

```plaintext
Higer_lower/
├── main.py          # Primary game script and dataset
├── DRY_RUN.md       # Line-by-line visual dry run & variable state trace
├── README.md        # Project documentation and flowchart
├── .gitignore       # Python gitignore configuration
└── LICENSE          # MIT License
```

---

## How to Run

### Prerequisites
- Python 3.8 or higher installed on your system.

### Execution

1. Clone the repository:
   ```bash
   git clone https://github.com/rohitYaduvanshi/Higher-Lower-Game.git
   ```

2. Navigate into the directory:
   ```bash
   cd Higher-Lower-Game
   ```

3. Run the script:
   ```bash
   python main.py
   ```

---

## Detailed Code Execution & Dry Run

For an in-depth, line-by-line breakdown of the code execution, memory state tracking, and sample dry run iterations, refer to [DRY_RUN.md](DRY_RUN.md).

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Author

**Rohit Kumar**
- GitHub: [@rohitYaduvanshi](https://github.com/rohitYaduvanshi)
