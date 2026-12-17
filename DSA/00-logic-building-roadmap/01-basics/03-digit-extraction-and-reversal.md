# 03 — Digit Extraction & Number Reversal Pattern

> **Pattern First:** Kisi bhi number ke digits ek-ek karke nikalne ka universal formula:  
> - **Last digit lo:** `digit = n % 10`  
> - **Last digit hatao:** `n = n // 10`  
> - **Naya number banao:** `rev = rev * 10 + digit`  
> - **Stop condition:** `while n > 0:`

---

## 1. Problem Statement
Ek non-negative integer `n` diya hai (e.g., `1221` ya `1234`). Check karo ki kya `n` ek **Palindrome** number hai (aage aur peeche se same padha jata hai) — bina string mein convert kiye!

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input ek integer `n` hai (e.g., `1221`). Output `True` ya `False`.
- *Then I notice:* Agar main `n` ko reverse kar doon aur `original == reversed` check karoon, toh answer mil jayega!
- *Wait — ek catch hai!* Digits nikalne ke liye mujhe `n = n // 10` karna padega, jisse loop ke end mein `n` zero (`0`) ban jayega! Agar main `n` ko `rev` se compare karunga toh `0 == 1221` False aayega!
- *So I decide:* Loop se pehle `original = n` save kar lunga. Phir `rev = 0` se start karke har digit `rev = rev * 10 + digit` mein jodta jaunga.

---

## 3. Plain-English Steps
1. `original = n` save karo (taaki comparison ke liye bacha rahe).
2. `rev = 0` initialize karo.
3. Jab tak `n > 0` hai:
   - `digit = n % 10` nikalo.
   - `rev = rev * 10 + digit` update karo.
   - `n = n // 10` karke last digit hatao.
4. Loop ke baad return karo `original == rev`.

---

## 4. Pseudocode
```text
FUNCTION is_palindrome_number(n):
    IF n < 0:
        RETURN FALSE

    original = n
    rev = 0

    WHILE n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    RETURN original == rev
```

---

## 5. Dry Run Table
Input: `n = 121`

| Round | `n > 0`? | `digit = n % 10` | `rev = rev * 10 + digit` | `n = n // 10` |
|---|---|---|---|---|
| Start | — | — | `0` | `121` (`original = 121`) |
| 1 | True | `1` | `0 * 10 + 1 = 1` | `12` |
| 2 | True | `2` | `1 * 10 + 2 = 12` | `1` |
| 3 | True | `1` | `12 * 10 + 1 = 121` | `0` |
| 4 | False → STOP | — | `121` | `0` |

Check: `original (121) == rev (121)` → **`True`**.

---

## 6. Final Code (Python)
```python
def is_palindrome_number(n):
    # Negative numbers palindrome nahi hote (e.g., -121 != 121-)
    if n < 0:
        return False

    original = n  # Original value bachao kyunki n loop mein 0 ho jayega
    rev = 0

    while n > 0:
        digit = n % 10           # Last digit nikalo
        rev = rev * 10 + digit   # Reversed number build karo
        n //= 10                 # Last digit hatao (update step!)

    return original == rev


print(is_palindrome_number(121))   # True
print(is_palindrome_number(123))   # False
print(is_palindrome_number(0))     # True
```

---

## 7. Common Mistakes Beginners Make
1. **`original = n` save karna bhool jana:** End mein `n == rev` likhna, jahan `n` already `0` ho chuka hota hai.
2. **`n //= 10` bhool jana:** Infinite loop! `n` kabhi `0` nahi hoga.
3. **`n / 10` use karna `n // 10` ki jagah:** Python mein `/` float deta hai (`12.1`), integer division ke liye `//` zaroori hai.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Digit Extraction (`% 10` & `// 10`)**
- **3 Similar Problems:**
  1. Sum of digits of a number (`total += n % 10`).
  2. Armstrong number check (har digit ki power `num_digits` ka sum).
  3. Count how many times digit `k` appears in `n`.

---

## 9. Backend Connection
- **Checksums & Card/ID Validation:** Credit card (Luhn algorithm) aur Aadhaar/PAN/ISBN check digits mein number ke har digit ko `% 10` aur `// 10` se process kiya jata hai.
- **OTP / Base-62 Short URL Encoding:** Base conversion (`% 62`, `// 62` just like `% 10`, `// 10`) URL shorteners (bit.ly) mein unique short codes banane ke liye use hota hai!

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek positive integer `n` ke saare digits ka **product** nikalo (e.g., `234` → `2 * 3 * 4 = 24`).
2. **Easy-Medium:** Ek number `n` mein **even digits** aur **odd digits** ka alag-alag count return karo (`n = 0` ko handle karna!).
3. **Medium:** Ek integer `n` ke digits ko **single digit** banne tak add karte raho (e.g., `9875` → `9+8+7+5 = 29` → `2+9 = 11` → `1+1 = 2`).

*(Solutions: [solutions.md](./solutions.md))*
