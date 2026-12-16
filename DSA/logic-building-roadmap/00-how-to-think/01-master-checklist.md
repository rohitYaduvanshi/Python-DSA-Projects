# 01 — The Master Checklist (Har Problem Start Karne Ka Formula)

Jab bhi tumhare saamne koi naya problem aaye — chahe DSA ho ya backend API — **seedha keyboard pe haath mat rakho**. Ye 6-step checklist follow karo.

---

## 🧠 The 6 Questions Jo Har Problem Se Pehle Poochhne Hain

### 1. Input aur Output kya hai?
- **Input:** Mujhe kya mil raha hai? (ek integer `n`, ek list `nums`, ek string `s`, ya JSON dict?)
- **Output:** Mujhe kya return/print karna hai? (`True/False`, ek number, ek list, ya modified array?)
- **Edge cases:** Agar input empty (`[]`, `""`), `0`, ya negative ho toh kya aana chahiye?

### 2. Mujhe kaunse Variables chahiye?
Socho: *"Ek insaan is kaam ko haath se karega toh use kya-kya yaad rakhna padega?"*
- Count rakhna hai? → `count`
- Sum ya product jama karna hai? → `total`
- Abhi tak ka best answer rakhna hai? → `max_val` / `ans`
- Position track karni hai? → `i`, `left`, `right`

### 3. Initialization (Shuruat ki value kya hogi?)
Ye sabse zyada galti wali jagah hai:
- **Counting / Sum:** `0` se start karo (`count = 0`, `total = 0`).
- **Multiplication / Factorial:** `1` se start karo (`prod = 1`).
- **Maximum dhoondhna hai:** `arr[0]` se start karo (ya `float('-inf')`), `0` se mat karo agar negative numbers aa sakte hain!
- **Loop ke BAHAR initialize karo**, andar nahi — warna har round mein reset ho jayega!

### 4. One Step (Ek round mein kya kaam karna hai?)
Poora problem ek saath mat socho. Bas **ek element / ek step** ke baare mein socho:
- *"Agar mere paas ek number `x` aaya, toh main uske saath kya karunga?"*
- Check karunga (`if`), add karunga (`+=`), ya store karunga (`seen.add(x)`)?

### 5. Update (Agle step pe kaise badhna hai?)
Har loop mein kuch na kuch badalna chahiye, warna infinite loop ban jayega:
- `for` loop khud `i` badhata hai.
- `while` loop mein tumhein khud update likhna padega (`n = n // 10`, `left += 1`, `right -= 1`).

### 6. Stop Condition (Kab rukna hai?)
- `while n > 0:` (jab saare digits khatam ho jayein)
- `while left < right:` (jab dono pointers mil jayein)
- `if idx == len(arr):` (recursion mein jab end aa jaye)

---

## 📝 Quick Pocket Card (Notebook ke first page pe likh lo)

```text
1. Input / Output + 1 small example likho
2. Variables choose karo
3. Loop ke BAHAR initialize karo
4. Ek step ka logic likho
5. Update rule likho (next step)
6. Stop condition check karo
```

---

## 🎯 Next Action (Abhi Practice Karo!)
Sirf padhna kaafi nahi hai — ab [04-thinking-and-pseudocode-tasks.md](./04-thinking-and-pseudocode-tasks.md) kholo aur **8 Thinking + Pseudocode Tasks** khud solve karo!
