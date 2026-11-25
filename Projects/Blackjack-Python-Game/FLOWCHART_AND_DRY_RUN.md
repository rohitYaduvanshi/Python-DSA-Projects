# 🃏 Blackjack Game - Flowchart aur Har Ek Line ka Dry Run (Hinglish Me)

Yeh document **Blackjack Game** (`project.py`) ke har ek concept, decision logic, flowchart aur **line-by-line dry run** ko aasan Hinglish me step-by-step explain karta hai.

---

## 📑 Table of Contents (Index)
1. [Game ke Rules aur Card Values](#1-game-ke-rules-aur-card-values)
2. [Complete Game Logic ka Flowchart (Mermaid)](#2-complete-game-logic-ka-flowchart-mermaid)
3. [Functions ke Dedicated Flowcharts](#3-functions-ke-dedicated-flowcharts)
   - [Deal Card Flowchart](#a-deal_card-flowchart)
   - [Calculate Score Flowchart](#b-calculate_scorecards-flowchart)
   - [Compare Score Decision Tree](#c-compare_score-decision-tree)
4. [Line-by-Line Code Breakdown & Hinglish Explanation (Lines 1 to 86)](#4-line-by-line-code-breakdown--hinglish-explanation)
5. [Exhaustive Dry Run Cases (Variable State Tracking Table ke Saath)](#5-exhaustive-dry-run-cases)
   - [Case 1: User ko instant Blackjack mil gaya (Natural 21)](#case-1-user-ko-instant-blackjack-mil-gaya-natural-21)
   - [Case 2: Computer ko Blackjack mil gaya](#case-2-computer-ko-blackjack-mil-gaya)
   - [Case 3: User ne extra card liya aur Bust ho gaya (> 21)](#case-3-user-ne-extra-card-liya-aur-bust-ho-gaya--21)
   - [Case 4: Ace (11) ka 1 me convert hona (Soft Ace Adjustment)](#case-4-ace-11-ka-1-me-convert-hona-soft-ace-adjustment)
   - [Case 5: Computer 17 se kam par card draw karta hai aur Bust ho jata hai](#case-5-computer-17-se-kam-par-card-draw-karta-hai-aur-bust-ho-jata-hai)
   - [Case 6: Dono Stand karte hain aur Normal Comparison / Draw hota hai](#case-6-dono-stand-karte-hain-aur-normal-comparison--draw-hota-hai)
6. [Key Takeaways aur Coding Best Practices](#6-key-takeaways-aur-coding-best-practices)

---

## 1. Game ke Rules aur Card Values

1. **Deck ke Cards**: `[11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]`
   - Numbers 2 se 10 ki value wahi number hoti hai.
   - Jack (J), Queen (Q), King (K) sabhi ki value **10** hoti hai (isiliye list me char baar `10` hai).
   - Ace (A) ki default value **11** hoti hai, par agar total score 21 se zyada ho jaye toh Ace automatically **1** ban jata hai.
2. **Blackjack (Natural 21)**: Pehle 2 cards me hi agar ek Ace (11) aur ek 10-value card aa jaye (sum = 21), toh use Blackjack bolte hain. Is program me Blackjack ko score `0` se represent kiya gaya hai.
3. **Bust**: Agar score 21 se zyada ho jaye toh player turant haar jata hai.
4. **Computer / Dealer Rule**: Computer tab tak card uthata rahega jab tak uska score **17 ya usse zyada** na ho jaye (jab tak Blackjack na ho).

---

## 2. Complete Game Logic ka Flowchart (Mermaid)

```mermaid
flowchart TD
    Start([Start Program]) --> AskPlay{Kya user khelna chahta hai? 'y' or 'n'}
    AskPlay -- 'n' --> EndProgram([Exit Game])
    AskPlay -- 'y' --> ClearScreen[Screen par new lines print karo]
    ClearScreen --> ShowLogo[Blackjack ASCII Art Logo print karo]
    ShowLogo --> InitVars[Variables initialize karo: user_cards, computer_cards, is_game_over = False]
    InitVars --> DealInitial[Dono ko 2-2 cards do deal_card se]
    
    DealInitial --> UserTurnLoop{is_game_over == False?}
    
    UserTurnLoop -- Yes --> CalcBoth[calculate_score call karo dono ke liye]
    CalcBoth --> ShowCards[User ke cards + score aur Computer ka 1st card dikhao]
    ShowCards --> CheckInstantOver{Kya user_score == 0 ya computer_score == 0 ya user_score > 21?}
    
    CheckInstantOver -- Yes --> SetGameOverTrue[is_game_over = True]
    CheckInstantOver -- No --> AskHitOrStand{User se input lo: 'y' for Hit, 'n' for Pass}
    
    AskHitOrStand -- 'y' (Hit) --> UserDraw[user_cards me deal_card append karo]
    UserDraw --> UserTurnLoop
    
    AskHitOrStand -- 'n' (Pass) --> SetGameOverTrue
    SetGameOverTrue --> DealerTurnLoop{Computer score != 0 aur Computer score < 17?}
    
    DealerTurnLoop -- Yes --> DealerDraw[Computer card draw kare deal_card se]
    DealerDraw --> DealerCalc[calculate_score computer_cards]
    DealerCalc --> DealerTurnLoop
    
    DealerTurnLoop -- No --> FinalHands[Final hands aur final scores display karo]
    FinalHands --> CompareScore[compare_score call karo aur winner declare karo]
    CompareScore --> AskPlay
```

---

## 3. Functions ke Dedicated Flowcharts

### A. `deal_card()` Flowchart
Yeh function card deck me se ek random card nikal kar deta hai.

```mermaid
flowchart LR
    StartDeal([deal_card call hua]) --> DeckList["cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]"]
    DeckList --> PickRandom["random.choice(cards)"]
    PickRandom --> ReturnCard(["Return selected card"])
```

### B. `calculate_score(cards)` Flowchart
Yeh function cards ki list ka score nikalta hai aur Blackjack (0) ya Ace (11 -> 1) handle karta hai.

```mermaid
flowchart TD
    StartCalc([calculate_score cards]) --> CheckBJ{"sum(cards) == 21 AND len(cards) == 2?"}
    CheckBJ -- Yes (Blackjack) --> ReturnZero["Return 0 (Specifies Blackjack)"]
    CheckBJ -- No --> CheckAce{"11 in cards AND sum(cards) > 21?"}
    CheckAce -- Yes --> ConvertAce["cards.remove(11) aur cards.append(1)"]
    ConvertAce --> ReturnSum["Return sum(cards)"]
    CheckAce -- No --> ReturnSum
```

### C. `compare_score()` Decision Tree
Yeh function user aur computer ke scores ko compare karke final result text return karta hai.

```mermaid
flowchart TD
    StartComp([compare_score user_score, computer_score]) --> Cond1{"user_score == computer_score?"}
    Cond1 -- Yes --> Res1["Return 'Draw'"]
    Cond1 -- No --> Cond2{"user_score == 0?"}
    Cond2 -- Yes --> Res2["Return 'You won with a Blackjack :)'"]
    Cond2 -- No --> Cond3{"computer_score == 0?"}
    Cond3 -- Yes --> Res3["Return 'Lose, Opponent has Blackjack :('"]
    Cond3 -- No --> Cond4{"user_score > 21?"}
    Cond4 -- Yes --> Res4["Return 'You went over, You lose :('"]
    Cond4 -- No --> Cond5{"computer_score > 21?"}
    Cond5 -- Yes --> Res5["Return 'Opponent went over, You won :)'"]
    Cond5 -- No --> Cond6{"user_score > computer_score?"}
    Cond6 -- Yes --> Res6["Return 'You win :)'"]
    Cond6 -- No --> Res7["Return 'You lose :('"]
```

---

## 4. Line-by-Line Code Breakdown & Hinglish Explanation

Yahan `project.py` ke har ek line ka post-mortem aur Hinglish explanation hai:

### **Line 1: `import random`**
- **Code:** `import random`
- **Hinglish Explanation:** Python ke built-in `random` module ko import kiya gaya hai taaki hum deck me se randomly card choose kar sakein (`random.choice`).

---

### **Lines 4-14: Logo Variable**
- **Code:**
  ```python
  #LOGO
  logo = r"""
  .------.            _     _            _    _            _
  |A_  _ |.          | |   | |          | |  (_)          | |
  ...
  """
  ```
- **Hinglish Explanation:** Yeh raw string (`r"""..."""`) me ASCII art banner store karta hai. Game start hote hi yeh cool visual terminal me dikhta hai.

---

### **Lines 17-20: Function `deal_card()`**
- **Line 17:** `def deal_card():`
  - Function define ho raha hai jo deck me se 1 card nikalega.
- **Line 18:** `    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]`
  - Standard Blackjack card deck values. Ace = 11, 2 se 9 face values, aur 10, J, Q, K chaaro ke liye `10`.
- **Line 19:** `    card = random.choice(cards)`
  - `random.choice()` is list me se koi bhi ek card bina kisi bias ke randomly pick karta hai.
- **Line 20:** `    return card`
  - Chuna hua card caller function ko return kar deta hai.

---

### **Lines 23-31: Function `calculate_score(cards)`**
- **Line 23:** `def calculate_score(cards):`
  - Yeh function cards ki list lega (jaise `[10, 7]` ya `[11, 10]`) aur total score calculate karke return karega.
- **Line 24:** `#Take a list of cards and return the score of calculated from the cards`
  - Code comment jo function ka purpose batata hai.
- **Line 25:** `    if sum(cards) == 21 and len(cards) == 2:`
  - **Check 1 (Blackjack Check):** Agar exactly 2 cards hain aur unka sum 21 hai (jaise Ace + 10 = 21), toh yeh **Blackjack** hai.
- **Line 26:** `        return 0`
  - Blackjack ko hum normal 21 se alag pehchanne ke liye `0` return karte hain. Blackjack sabse bada hand hota hai.
- **Line 27:** `    if 11 in cards and sum(cards) > 21:`
  - **Check 2 (Bust Prevention via Ace):** Agar sum 21 se upar nikal gaya (jaise 11 + 8 + 5 = 24) aur haath me Ace (`11`) mojud hai.
- **Line 28:** `        cards.remove(11)`
  - List me se 11 ko hata diya jata hai.
- **Line 29:** `        cards.append(1)`
  - 11 ki jagah `1` daal diya jata hai. Ab naya sum: 24 - 11 + 1 = 14 ho jayega! Player bust hone se bach gaya.
- **Line 31:** `    return sum(cards)`
  - Cards ka final total sum return kar deta hai.

---

### **Lines 33-47: Function `compare_score(user_score, computer_score)`**
- **Line 33:** `def compare_score(user_score, computer_score):`
  - Dono players ke scores compare karke message decide karta hai.
- **Line 34-35:** `if user_score == computer_score: return "Draw"`
  - Agar dono ka score barabar hai (jaise dono 18 ya dono 0), match Tie ho gaya.
- **Line 36-37:** `elif user_score == 0: return "You won with a Blackjack :) "`
  - Agar user ka score 0 hai (matlab Blackjack), user jeet gaya!
- **Line 38-39:** `elif computer_score == 0: return "Lose, Opponent has Blackjack :( "`
  - Agar computer ka score 0 hai, toh opponent Blackjack se jeeta, user haar gaya.
- **Line 40-41:** `elif user_score > 21: return "You went over, You lose :( "`
  - Agar user 21 se upar chala gaya (Bust), user haar gaya.
- **Line 42-43:** `elif computer_score > 21: return "Opponent went over, You won :)"`
  - Agar computer 21 se upar chala gaya (Bust), user jeet gaya.
- **Line 44-45:** `elif user_score > computer_score: return "You win :)"`
  - Agar dono safe hain (<= 21), par user ka score computer se zyada hai, user jeeta!
- **Line 46-47:** `else: return "You lose :("`
  - Baki sabhi cases me (matlab computer ka score user se zyada hai), user haar gaya.

---

### **Lines 49-82: Function `play_game()`**
- **Line 49:** `def play_game():`
  - Main game match ka logic yahan execute hota hai.
- **Line 50:** `    print(logo)`
  - Blackjack ka ASCII art banner print hota hai.
- **Line 51:** `    user_cards = []`
  - User ke cards store karne ke liye empty list.
- **Line 52:** `    computer_cards = []`
  - Computer ke cards store karne ke liye empty list.
- **Line 53:** `    computer_score = -1`
  - Computer score ka initial placeholder value (-1 se initialize kiya).
- **Line 54:** `    user_score = -1`
  - User score ka initial placeholder value.
- **Line 55:** `    is_game_over = False`
  - Game status flag. Jab tak round chal raha hai yeh `False` rahega.
- **Lines 57-59:**
  ```python
  for _ in range(2):
      user_cards.append(deal_card())
      computer_cards.append(deal_card())
  ```
  - Loop 2 baar chalta hai. User aur computer dono ko shuruwat me **2-2 cards** mil jaate hain.

#### **User ka Turn (Lines 62-75):**
- **Line 62:** `    while not is_game_over:`
  - Jab tak `is_game_over` `False` hai, user ka turn chalta rahega.
- **Line 63:** `        user_score = calculate_score(user_cards)`
  - User ke cards ka fresh score nikala gaya.
- **Line 64:** `        computer_score = calculate_score(computer_cards)`
  - Computer ke cards ka fresh score nikala gaya.
- **Line 65:** `        print(f"Your cards: {user_cards}, Current score: {user_score}")`
  - User ko uske saare cards aur current total score screen par dikhaya gaya.
- **Line 66:** `        print(f"Computer's first card: {computer_cards[0]}")`
  - Blackjack rule: Dealer ka sirf **pehla card** dikhaya jata hai, doosra card hidden rehta hai.
- **Line 68:** `        if user_score == 0 or computer_score == 0 or user_score > 21:`
  - Check karo: Kya kisi ko Blackjack mila ya user 21 se bust ho gaya?
- **Line 69:** `            is_game_over = True`
  - Agar haan, toh user ka turn yahi khatam (`is_game_over = True`).
- **Line 70:** `        else:`
  - Agar game continue reh sakta hai:
- **Line 71:** `            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")`
  - User se pucha gaya: 'y' dabao extra card (Hit) ke liye, 'n' dabao rukne (Pass/Stand) ke liye.
- **Line 72:** `            if user_should_deal == 'y':`
  - Agar user ne 'y' dabaya:
- **Line 73:** `                user_cards.append(deal_card())`
  - Ek naya card user ke haath me daal diya gaya.
- **Line 74:** `            else:`
  - Agar user ne 'n' (ya koi aur key) dabaya:
- **Line 75:** `                is_game_over = True`
  - User ne pass kiya, uska turn samapt.

#### **Dealer/Computer ka Turn (Lines 76-78):**
- **Line 76:** `    while computer_score != 0 and computer_score < 17:`
  - Casino Blackjack Rule: Computer tab tak card lega jab tak uska score Blackjack na ho (`!= 0`) aur score **17 se chhota** ho.
- **Line 77:** `        computer_cards.append(deal_card())`
  - Computer naya card draw karta hai.
- **Line 78:** `        computer_score = calculate_score(computer_cards)`
  - Computer ka naya score calculate hota hai.

#### **Final Result Display (Lines 80-82):**
- **Line 80:** `    print(f"Your final hand: {user_cards}, final score: {user_score}")`
  - User ka final hand aur score print kiya.
- **Line 81:** `    print(f"Computer's final hand: {computer_cards}, final score {computer_score}")`
  - Computer ka poora hand aur final score disclose kiya.
- **Line 82:** `    print(compare_score(user_score,computer_score))`
  - `compare_score` call karke winner ka final verdict print kiya.

---

### **Lines 84-86: Main Replay Loop**
- **Line 84:** `while input("Do you want to play a game of Blackjack? Type 'y' or 'n' : ") == 'y':`
  - Shuru me user se puchte hain: Blackjack khelna hai? Agar user 'y' press karega toh hi game start hoga. Har game khatam hone ke baad yeh dobara pucha jayega.
- **Line 85:** `    print('\n' * 20)`
  - Screen ko visually saaf (clear) karne ke liye 20 blank lines print ki jaati hain taaki naya game fresh dikhe.
- **Line 86:** `    play_game()`
  - Function ko call karke game execute kiya jata hai.

---

## 5. Exhaustive Dry Run Cases

Chaliye code ko alag-alag realistic scenarios me dry run karke trace karte hain.

---

### Case 1: User ko instant Blackjack mil gaya (Natural 21)

#### **Scenario:**
- User deals: `[11, 10]` (Ace + King)
- Computer deals: `[10, 8]`

#### **Step-by-Step Execution Trace:**
| Step | Line No. | Code Executed | Variable States | Explanation |
|---|---|---|---|---|
| 1 | 58-59 | `for _ in range(2)` | `user_cards = [11, 10]`, `computer_cards = [10, 8]` | Dono ko 2-2 cards mile |
| 2 | 63 | `calculate_score(user_cards)` | `user_score = 0` | `sum == 21 and len == 2` -> Return `0` (Blackjack!) |
| 3 | 64 | `calculate_score(computer_cards)` | `computer_score = 18` | Sum = 18 |
| 4 | 65-66 | `print(...)` | Screen output | Cards aur score display hua |
| 5 | 68 | `if user_score == 0 ...` | Condition **True** | User ka score 0 hai |
| 6 | 69 | `is_game_over = True` | `is_game_over = True` | User turn loop turant terminate hua |
| 7 | 76 | `while computer_score != 0 and < 17` | Condition **False** (18 >= 17) | Computer ko draw karne ki zaroorat nahi |
| 8 | 82 | `compare_score(0, 18)` | Checks `user_score == 0` | Output: **"You won with a Blackjack :) "** |

---

### Case 2: Computer ko Blackjack mil gaya

#### **Scenario:**
- User deals: `[10, 7]` (Score 17)
- Computer deals: `[11, 10]` (Ace + Queen)

#### **Step-by-Step Execution Trace:**
| Step | Line No. | Code Executed | Variable States | Explanation |
|---|---|---|---|---|
| 1 | 58-59 | `user_cards.append()`, `computer_cards.append()` | `user_cards = [10, 7]`, `computer_cards = [11, 10]` | Initial 2-2 cards |
| 2 | 63-64 | `calculate_score()` | `user_score = 17`, `computer_score = 0` | Computer ko 0 (Blackjack) mila |
| 3 | 68-69 | `if computer_score == 0:` | `is_game_over = True` | Game loop terminate |
| 4 | 76 | `computer_score != 0 and ...` | `0 != 0` is **False** | Computer loop nahi chalega |
| 5 | 82 | `compare_score(17, 0)` | `computer_score == 0` | Output: **"Lose, Opponent has Blackjack :( "** |

---

### Case 3: User ne extra card liya aur Bust ho gaya (> 21)

#### **Scenario:**
- User initial: `[10, 6]` (Score 16)
- Computer initial: `[9, 8]` (Score 17, visible card 9)
- User inputs: `'y'` (Hit)
- User receives card: `8`

#### **Step-by-Step Execution Trace:**
| Step | Line No. | Code Executed | Variable States | Explanation |
|---|---|---|---|---|
| 1 | 58-59 | Initial Deal | `user_cards = [10, 6]`, `computer_cards = [9, 8]` | Scores 16 & 17 |
| 2 | 68 | Check instant game over | All checks **False** | Game continue hoga |
| 3 | 71 | `user_should_deal = input()` | `user_should_deal = 'y'` | User ne Hit manga |
| 4 | 73 | `user_cards.append(deal_card())` | `user_cards = [10, 6, 8]` | 8 add hua |
| 5 | 63 | `user_score = calculate_score()` | `user_score = 24` | 10+6+8 = 24, koi Ace nahi hai |
| 6 | 68-69 | `if user_score > 21:` | `is_game_over = True` | 24 > 21 hai, so loop end |
| 7 | 76 | `computer_score < 17` | `17 < 17` is **False** | Computer draw nahi karega |
| 8 | 82 | `compare_score(24, 17)` | Checks `user_score > 21` | Output: **"You went over, You lose :( "** |

---

### Case 4: Ace (11) ka 1 me convert hona (Soft Ace Adjustment)

Yeh Blackjack ka sabse critical rule hai!

#### **Scenario:**
- User initial: `[11, 7]` (Ace + 7 = 18)
- Computer initial: `[10, 7]` (Score 17)
- User inputs: `'y'` (Hit)
- User receives card: `6`

#### **Step-by-Step Execution Trace:**
| Step | Line No. | Code Executed | Variable States | Explanation |
|---|---|---|---|---|
| 1 | 73 | `user_cards.append(6)` | `user_cards = [11, 7, 6]` | Sum = 11 + 7 + 6 = 24 |
| 2 | 23 | `calculate_score([11, 7, 6])` | Entering function | Check conditions |
| 3 | 25 | `sum == 21 and len == 2` | `24 == 21 and 3 == 2` -> **False** | Not a 2-card Blackjack |
| 4 | 27 | `if 11 in cards and sum(cards) > 21` | `11 in [11, 7, 6]` and `24 > 21` -> **True** | Ace ko convert karna hoga |
| 5 | 28 | `cards.remove(11)` | `user_cards = [7, 6]` | 11 nikal gaya |
| 6 | 29 | `cards.append(1)` | `user_cards = [7, 6, 1]` | 1 add ho gaya |
| 7 | 31 | `return sum(cards)` | Returns `7 + 6 + 1 = 14` | User bust hone se bacha, naya score 14! |
| 8 | 65 | `print(...)` | Output: `Your cards: [7, 6, 1], Current score: 14` | User ab aur card le sakta hai |

---

### Case 5: Computer 17 se kam par card draw karta hai aur Bust ho jata hai

#### **Scenario:**
- User: `[10, 8]` (Score 18), user inputs `'n'` (Pass)
- Computer initial: `[10, 5]` (Score 15 < 17)
- Computer draws card: `8`

#### **Step-by-Step Execution Trace:**
| Step | Line No. | Code Executed | Variable States | Explanation |
|---|---|---|---|---|
| 1 | 71-75 | `user_should_deal = 'n'` | `is_game_over = True` | User stands on 18 |
| 2 | 76 | `while computer_score != 0 and computer_score < 17:` | `15 < 17` is **True** | Computer must hit! |
| 3 | 77 | `computer_cards.append(deal_card())` | `computer_cards = [10, 5, 8]` | 8 add hua |
| 4 | 78 | `computer_score = calculate_score()` | `computer_score = 23` | 10 + 5 + 8 = 23 (No Ace) |
| 5 | 76 | Loop check: `23 < 17` | Condition **False** | Computer loop exits |
| 6 | 82 | `compare_score(18, 23)` | Checks `computer_score > 21` | Output: **"Opponent went over, You won :)"** |

---

### Case 6: Dono Stand karte hain aur Normal Comparison / Draw hota hai

#### **Subcase 6A: User Wins with Higher Score**
- User: `[10, 9]` (Score 19)
- Computer: `[10, 8]` (Score 18)
- `compare_score(19, 18)` -> Line 44: `user_score > computer_score` -> Output: **"You win :)"**

#### **Subcase 6B: Computer Wins with Higher Score**
- User: `[10, 7]` (Score 17)
- Computer: `[10, 9]` (Score 19)
- `compare_score(17, 19)` -> Line 46: `else` -> Output: **"You lose :("**

#### **Subcase 6C: Draw (Tie)**
- User: `[10, 10]` (Score 20)
- Computer: `[10, 10]` (Score 20)
- `compare_score(20, 20)` -> Line 34: `user_score == computer_score` -> Output: **"Draw"**

---

## 6. Key Takeaways aur Coding Best Practices

1. **Sentinel Score (0 for Blackjack):** Normal 21 aur 2-card Natural 21 (Blackjack) me farak karne ke liye `0` use kiya gaya hai, kyunki Blackjack normal 3-card 21 se bhi jeet-ta hai.
2. **Dynamic Ace Handling:** Ace ko pehle 11 maana jata hai aur jab tak total safe hai 11 rehta hai; bust hote hi seamlessly `1` ban jata hai.
3. **Infinite Deck Approximation:** `cards` list se random choice bina card count decrease kiye cards choose karti hai, jo ki multi-deck casino blackjack shoe ko simulate karta hai.
4. **Clean Functional Separation:** Deal, Calculate, Compare aur Play alag-alag pure functions me divided hain, jisse debugging aur testing bohot simple ho jati hai.
