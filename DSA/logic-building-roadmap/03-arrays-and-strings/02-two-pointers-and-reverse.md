# 02 — Two Pointers & In-Place Reverse Pattern

> **Pattern First:** Jab bhi tumhein ek array/string ko **reverse** karna ho, **palindrome** check karna ho, ya **sorted array mein pair** dhoondhna ho — **2 pointers (`left = 0`, `right = n - 1`)** lagao aur `while left < right:` tak dono ko beech ki taraf move karo.

---

## 1. Problem Statement
Ek string `s` di gayi hai (e.g., `"A man, a plan, a canal: Panama"`). Check karo ki kya ye **Valid Palindrome** hai — sirf alphanumeric characters (`a-z`, `0-9`) ko consider karo aur uppercase/lowercase ignore karo.

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input ek string `s` hai jisme spaces aur punctuation (`:`, `,`) bhi ho sakte hain. Output `True` ya `False`.
- *Then I notice:* Ek tarika hai ki nayi clean string banaun aur reverse karke compare karoon — lekin isme extra memory (`O(n)`) lagegi. Kya main bina extra string banaye `O(1)` space mein kar sakta hoon?
- *So I decide:* **Two Pointers**! `left = 0` start pe aur `right = len(s) - 1` end pe rakho.
- *One step:*
  - Agar `s[left]` letter/digit nahi hai → `left += 1` (skip!).
  - Agar `s[right]` letter/digit nahi hai → `right -= 1` (skip!).
  - Warna dono ko lowercase karke compare karo: agar match nahi → `False`! Match ho toh `left += 1`, `right -= 1`.

---

## 3. Plain-English Steps
1. `left = 0`, `right = len(s) - 1` set karo.
2. Jab tak `left < right`:
   - Agar `s[left]` alphanumeric nahi hai, `left += 1` aur `continue`.
   - Agar `s[right]` alphanumeric nahi hai, `right -= 1` aur `continue`.
   - Agar `s[left].lower() != s[right].lower()`, turant `False` return karo.
   - `left += 1` aur `right -= 1` karo.
3. Loop complete ho jaye toh `True` return karo.

---

## 4. Pseudocode
```text
FUNCTION is_valid_palindrome(s):
    left = 0
    right = length(s) - 1

    WHILE left < right:
        IF NOT is_alnum(s[left]):
            left = left + 1
            CONTINUE
        IF NOT is_alnum(s[right]):
            right = right - 1
            CONTINUE

        IF lower(s[left]) != lower(s[right]):
            RETURN FALSE

        left = left + 1
        right = right - 1

    RETURN TRUE
```

---

## 5. Dry Run Table
Input: `s = "A b, a"` (`len = 6`, indices `0..5`)

| Round | `left` | `right` | `s[left]` | `s[right]` | Action |
|---|---|---|---|---|---|
| 1 | `0` | `5` | `'A'` | `'a'` | `'a' == 'a'` → `left=1, right=4` |
| 2 | `1` | `4` | `' '` | `' '` | Not alnum → `left=2` |
| 3 | `2` | `4` | `'b'` | `' '` | Right not alnum → `right=3` |
| 4 | `2` | `3` | `'b'` | `','` | Right not alnum → `right=2` |
| 5 | `2` | `2` | — | — | `left < right` False → STOP |

Return: **`True`**.

---

## 6. Final Code (Python)
```python
def is_valid_palindrome(s):
    left, right = 0, len(s) - 1

    while left < right:
        # Non-alphanumeric characters ko skip karo
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue

        # Case-insensitive comparison
        if s[left].lower() != s[right].lower():
            return False

        # Dono pointers ko andar move karo
        left += 1
        right -= 1

    return True


print(is_valid_palindrome("A man, a plan, a canal: Panama"))  # True
print(is_valid_palindrome("race a car"))                      # False
```

---

## 7. Common Mistakes Beginners Make
1. **`while left <= right:` vs `left < right:`** — Reverse/Palindrome mein `left == right` middle element hota hai, use khud se compare ya swap karne ki zaroorat nahi.
2. **`continue` bhool jana** jab non-alphanumeric skip karte ho — warna usi round mein `s[left]` aur `s[right]` compare bhi ho jayenge!
3. **Nayi string banakar `O(n)` space waste karna** jab `O(1)` in-place possible ho.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Opposite-Direction Two Pointers (`left = 0`, `right = n - 1`)**
- **3 Similar Problems:**
  1. Reverse an array or list of characters in-place (`arr[left], arr[right] = arr[right], arr[left]`).
  2. Two Sum II (Sorted array mein target sum wala pair dhoondhna).
  3. Move all zeroes to the end (Fast & Slow pointers variant!).

---

## 9. Backend Connection
- **In-place data sanitization / normalization:** Large log buffers ya byte streams ko bina extra memory copy kiye reverse/trim karne mein two pointers use hote hain.
- **Range / Window merging:** Sorted timestamps ya booking slots compare karne mein left/right pointers use hote hain.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek list `arr` ko in-place reverse karo (bina `.reverse()` ya `[::-1]` use kiye).
2. **Easy-Medium:** Sorted array `nums` aur `target` diya hai. Do indices return karo jinka sum `target` ho (`Two Sum II`).
3. **Medium:** Ek array `nums` mein saare `0`s ko end mein move karo bina non-zero elements ka order bigade (in-place!).

*(Solutions: [solutions.md](./solutions.md))*
