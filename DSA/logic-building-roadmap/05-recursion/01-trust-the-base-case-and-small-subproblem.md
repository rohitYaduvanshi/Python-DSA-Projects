# 01 — Recursion: Base Case & Trusting the Subproblem

> **Pattern First:** Recursion mein kabhi poora call stack dimaag mein trace mat karo — sirf **3 cheezein** likho:  
> 1. **Base Case:** Sabse chhota input jiska answer seedha pata hai (yahan rukna hai).  
> 2. **Recursive Leap of Faith:** Maan lo `solve(smaller)` tumhein bilkul sahi answer laakar dega!  
> 3. **Self Work:** Current step (`n` ya `arr[0]`) ko `small_ans` ke saath kaise combine karna hai?

---

## 1. Problem Statement
Ek non-negative integer `x` aur `n` diya hai. Recursion use karke `x` ki power `n` (`x^n`) calculate karo (e.g., `power(2, 4) = 16`).

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `x = 2, n = 4`. Output `16`.
- *What is the smallest input (Base Case)?* Jab `n == 0`, kisi bhi number ki power `0` kya hoti hai? `1`! Toh `if n == 0: return 1`.
- *What is the smaller subproblem?* `2^4` nikalne ke liye agar mujhe koi `2^3` laakar de de (`small_ans = power(x, n - 1)`), toh mujhe bas usme `x` multiply karna hai: `return x * small_ans`!
- *Can we optimize even further?* Haan! `2^4 = 2^2 * 2^2`. Agar `n` even hai toh `half = power(x, n // 2)`, answer `half * half`. Agar odd hai toh `x * half * half` (`O(log n)`!). Pehle simple version pakka karo, phir fast version dekho.

---

## 3. Plain-English Steps
1. **Base Case:** Agar `n == 0` hai, `1` return karo.
2. **Recursive Call:** `small_ans = power(x, n - 1)` call karo.
3. **Combine:** `x * small_ans` return karo.

---

## 4. Pseudocode
```text
FUNCTION power(x, n):
    IF n == 0:
        RETURN 1
    small_ans = power(x, n - 1)
    RETURN x * small_ans
```

---

## 5. Dry Run Table (Call Stack: Down & Up)
Input: `power(2, 3)`

| Call | `n == 0`? | Waits for... | Returns upward |
|---|---|---|---|
| `power(2, 3)` | False | `2 * power(2, 2)` | `2 * 4 = 8` |
| `power(2, 2)` | False | `2 * power(2, 1)` | `2 * 2 = 4` |
| `power(2, 1)` | False | `2 * power(2, 0)` | `2 * 1 = 2` |
| `power(2, 0)` | **True** | — | **`1`** |

---

## 6. Final Code (Python)
```python
def power(x, n):
    # Base case: n == 0 par recursion rukta hai
    if n == 0:
        return 1

    # Leap of faith: maan lo power(x, n-1) sahi answer dega
    small_ans = power(x, n - 1)

    # Self work: x ko small_ans se multiply karo
    return x * small_ans


print(power(2, 4))  # 16
print(power(5, 0))  # 1
```

---

## 7. Common Mistakes Beginners Make
1. **Base case bhool jana (ya galat likhna):** `RecursionError: maximum recursion depth exceeded` aayega!
2. **`n` ko chhota na karna (`power(x, n)` hi call kar dena):** Infinite recursion!
3. **`return` keyword bhool jana recursive call ke aage** jab function value return karne ke liye bana ho (warna `None * 2` → `TypeError`!).

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Linear Recursion (`Base Case` + `f(n-1)` + `Combine`)**
- **3 Similar Problems:**
  1. Factorial of `n` (`n * fact(n - 1)`).
  2. Sum of first `n` natural numbers (`n + sum_n(n - 1)`).
  3. Print `1` to `n` vs `n` to `1` (Head vs Tail recursion!).

---

## 9. Backend Connection
- **Nested JSON / Directory Trees:** Jab backend mein nested folders ya nested comments (Reddit/YouTube replies ke andar replies) traverse karne hote hain, depth unknown hoti hai — wahan recursion hi sabse clean tarika hota hai!
- **Retry with Exponential Backoff:** Failed API calls ko `2^attempt` seconds wait karke retry karna.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Recursion se `1` se `n` tak aur `n` se `1` tak numbers print karo (2 alag functions).
2. **Easy-Medium:** Recursion se ek number `n` ke saare digits ka sum nikalo (`sum_digits(472)` → `13`).
3. **Medium:** Fast Power (`O(log n)`) likho jahan `n` even hone par `half * half` aur odd hone par `x * half * half` use ho.

*(Solutions: [solutions.md](./solutions.md))*
