# 02 — Loops, Counting & Accumulation Pattern

> **Pattern First:** Jab bhi ek sequence ke har element pe ek hi kaam karna ho aur ek final number/result banana ho, use **Accumulator Pattern**: loop ke BAHAR `ans = 0` (ya `1`) rakho, loop ke ANDAR condition check karke `ans` update karo.

---

## 1. Problem Statement
Ek list of integers `nums` di gayi hai. Tumhein count karna hai ki usme kitne **even numbers** hain, aur unka **total sum** kya hai. (Dono return karo.)

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input kya hai? Ek list `nums` (e.g., `[3, 4, 7, 2, 8]`). Output kya hai? Do numbers: `(even_count, even_sum)`.
- *Then I notice:* Mujhe poori list ek-ek karke dekhni padegi. Har element pe sirf 1 sawal poochhna hai: *"Kya ye even hai (`x % 2 == 0`)?"*
- *So I decide:* Loop ke bahar 2 accumulator variables rakhunga: `count = 0` aur `total = 0`.
- *Then I check:* Agar `x` even hai toh `count` mein `1` badhaunga aur `total` mein `x` add karunga. Odd hai toh kuch nahi karna.

---

## 3. Plain-English Steps
1. `count = 0` aur `total = 0` initialize karo (loop ke bahar).
2. List ke har number `x` ke liye ek-ek karke iterate karo.
3. Check karo kya `x % 2 == 0` hai.
4. Agar haan, toh `count += 1` aur `total += x` karo.
5. Loop khatam hone par `(count, total)` return karo.

---

## 4. Pseudocode
```text
FUNCTION even_stats(nums):
    count = 0
    total = 0

    FOR EACH x IN nums:
        IF x % 2 == 0:
            count = count + 1
            total = total + x

    RETURN count, total
```

---

## 5. Dry Run Table
Input: `nums = [3, 4, 7, 2, 8]`

| Round | `x` | `x % 2 == 0`? | `count` | `total` |
|---|---|---|---|---|
| Start | — | — | `0` | `0` |
| 1 | `3` | False | `0` | `0` |
| 2 | `4` | True | `1` | `4` |
| 3 | `7` | False | `1` | `4` |
| 4 | `2` | True | `2` | `6` |
| 5 | `8` | True | `3` | `14` |
| End | — | — | Final: `3` | Final: `14` |

---

## 6. Final Code (Python)
```python
def even_stats(nums):
    # Loop ke bahar initialize karo taaki har round mein reset na ho
    count = 0
    total = 0

    for x in nums:
        # Check karo ki current element even hai ya nahi
        if x % 2 == 0:
            count += 1      # Count 1 badhao
            total += x      # Value ko accumulator mein add karo

    return count, total


print(even_stats([3, 4, 7, 2, 8]))  # (3, 14)
print(even_stats([]))               # (0, 0) -> empty list bhi safe hai!
```

---

## 7. Common Mistakes Beginners Make
1. **`count = 0` ya `total = 0` loop ke andar likh dena:** Har round mein `0` reset ho jayega aur sirf last element ka result milega!
2. **`count += x` aur `total += 1` mix kar dena:** Counting mein hamesha `+ 1` hota hai, accumulation mein `+ x`.
3. **Loop ke andar hi `return` likh dena:** Pehle hi element pe function band ho jayega, baaki list check hi nahi hogi.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Linear Scan + Accumulator** (Loop ke bahar init → loop ke andar filter/update → loop ke baad return).
- **3 Similar Problems:**
  1. Count vowels in a string.
  2. Calculate factorial of `n` (`prod = 1` se initialize karke `prod *= i`).
  3. Find sum of positive numbers and count of negative numbers in a list.

---

## 9. Backend Connection
E-commerce backend mein jab user checkout karta hai:
- Cart items ki list pe loop chalta hai → `total_price += item.price * item.qty` aur `total_items += item.qty`.
- Analytics dashboard mein orders list pe loop → `paid_count += 1`, `revenue += order.amount`.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek string `s` mein kitne vowels (`a, e, i, o, u` — case-insensitive) hain, count karo.
2. **Easy-Medium:** Ek number `n` diya hai (`n >= 0`). Loop use karke `n!` (factorial) aur `1` se `n` tak ke odd numbers ka sum dono return karo.
3. **Medium:** Ek list of numbers `nums` mein check karo ki kitne numbers apne **pichle number se bade** hain (e.g., `[1, 3, 2, 5, 4]` → `3 > 1`, `5 > 2` → answer `2`).

*(Solutions: [solutions.md](./solutions.md))*
