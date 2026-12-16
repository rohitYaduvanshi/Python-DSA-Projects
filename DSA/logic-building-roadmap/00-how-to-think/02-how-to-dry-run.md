# 02 — How to Dry Run on Paper (Apna Code Khud Debug Karna Seekho)

Beginners ki sabse badi galti: code likha, Run dabaya, galat aaya toh random changes karne lage.  
Senior developers code chalane se pehle **paper pe dry run** karte hain.

---

## 📄 Dry Run Kya Hota Hai?

Computer ban jao! Ek table banao jisme **har variable ka ek column** ho aur **har round ki ek row** ho.

### Example: Find sum of digits of `n = 472`

```python
total = 0
while n > 0:
    digit = n % 10
    total += digit
    n = n // 10
```

Paper pe aisi table banao:

| Round | Condition (`n > 0`) | `digit = n % 10` | `total += digit` | `n = n // 10` |
|---|---|---|---|---|
| Start | — | — | `0` | `472` |
| 1 | `472 > 0` (True) | `2` | `0 + 2 = 2` | `47` |
| 2 | `47 > 0` (True) | `7` | `2 + 7 = 9` | `4` |
| 3 | `4 > 0` (True) | `4` | `9 + 4 = 13` | `0` |
| 4 | `0 > 0` (False) → **STOP** | — | Final: `13` | `0` |

---

## 🔍 Dry Run Se Kya Fayda Hota Hai?

1. **Off-by-one errors pakde jaate hain** (`<` vs `<=`, `range(n)` vs `range(1, n+1)`).
2. **Reset bug pakda jata hai:** Agar `total = 0` galti se loop ke andar hota, table mein turant dikh jata ki har round mein `total` wapas `0` ho raha hai.
3. **Infinite loop pakda jata hai:** Agar `n` change hi nahi ho raha toh har row mein `n = 472` dikhega.
4. **Interview mein impression:** Interviewer hamesha bolta hai *"Dry run your code on this test case."* Agar aadat hogi toh bina ghabraye kar doge.

---

## 🛠️ Practice Rule
Agle 14 din tak **har ek problem** run karne se pehle kam se kam **1 chhota input (`n=3` ya 4-element list)** paper pe dry run zaroor karo!
