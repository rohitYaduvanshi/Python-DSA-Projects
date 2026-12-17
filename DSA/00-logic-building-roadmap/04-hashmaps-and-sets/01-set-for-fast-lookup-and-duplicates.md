# 01 — Set for Fast Lookup & Duplicates Pattern

> **Pattern First:** Jab bhi list mein baar-baar check karna ho **"kya ye element pehle aa chuka hai?"** ya **"unique elements kitne hain?"** — list pe `in` (`O(n)`) mat lagao, **`set()` (`O(1)` lookup)** use karo!

---

## 1. Problem Statement
Ek list of integers `nums` di gayi hai (e.g., `[1, 2, 3, 1]`). Check karo ki kya list mein koi bhi element **ek se zyada baar** aaya hai (`Contains Duplicate`).

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `nums = [1, 2, 3, 1]`. Output `True` (kyunki `1` repeat hua) ya `False`.
- *Brute force:* Har element ko baaki sab se compare karoon → 2 nested loops (`O(n^2)`). Agar `10^5` elements hue toh TLE (Time Limit Exceeded) ho jayega!
- *Where is repeated work?* Main baar-baar poochh raha hoon *"Kya `x` pehle aa chuka hai?"*.
- *So I decide:* Ek **`seen = set()`** banaunga. List ke har number `x` ke liye:
  - Agar `x in seen` → turant `True` return karo!
  - Warna `seen.add(x)` karo aur aage badho.

---

## 3. Plain-English Steps
1. Ek empty set `seen = set()` initialize karo.
2. `nums` ke har element `x` ke liye:
   - Agar `x` pehle se `seen` mein hai → `True` return karo.
   - Warna `x` ko `seen` mein add karo.
3. Agar poori list khatam ho jaye aur koi duplicate na mile → `False` return karo.

---

## 4. Pseudocode
```text
FUNCTION contains_duplicate(nums):
    seen = empty set

    FOR EACH x IN nums:
        IF x IN seen:
            RETURN TRUE
        ADD x TO seen

    RETURN FALSE
```

---

## 5. Dry Run Table
Input: `nums = [4, 7, 2, 7]`

| Round | `x` | `x in seen`? | Action | `seen` after step |
|---|---|---|---|---|
| Start | — | — | — | `{}` |
| 1 | `4` | False | Add `4` | `{4}` |
| 2 | `7` | False | Add `7` | `{4, 7}` |
| 3 | `2` | False | Add `2` | `{4, 7, 2}` |
| 4 | `7` | **True** | Return `True` | `{4, 7, 2}` |

---

## 6. Final Code (Python)
```python
def contains_duplicate(nums):
    seen = set()  # O(1) average lookup time

    for x in nums:
        if x in seen:
            return True  # Pehla duplicate milte hi turant stop
        seen.add(x)

    return False


print(contains_duplicate([1, 2, 3, 1]))  # True
print(contains_duplicate([1, 2, 3, 4]))  # False
```

---

## 7. Common Mistakes Beginners Make
1. **`seen = []` (list) use karna `set()` ki jagah:** List mein `x in seen` `O(n)` hota hai, toh total code `O(n^2)` ho jata hai! Set mein `O(1)` hota hai.
2. **`seen = {}` likh kar empty set samajhna:** Python mein `{}` empty **dict** hota hai, empty set ke liye `set()` likhna padta hai.
3. **`len(set(nums)) != len(nums)` se bhi kar sakte hain**, par early-exit loop (`if x in seen: return True`) better hai kyunki pehle hi duplicate pe ruk jata hai.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Seen-Set (`O(1)` Membership Check)**
- **3 Similar Problems:**
  1. Intersection of Two Arrays (dono mein common unique elements).
  2. Missing Number (`0..n` mein se kaunsa number missing hai).
  3. Happy Number (cycle detect karne ke liye `seen` set).

---

## 9. Backend Connection
- **Duplicate Request / Idempotency Check:** Payment APIs mein `processed_order_ids = set()` (ya Redis Set) se check karte hain ki same `order_id` dobara charge na ho.
- **Permission / Blocklist Check:** Blocked IPs ya banned user tokens ko `set` mein rakh kar har incoming request pe `O(1)` mein check kiya jata hai.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Do lists `nums1` aur `nums2` di hain. Unke **common unique elements** ki list return karo.
2. **Easy-Medium:** `0` se `n` tak ke numbers ki list mein ek number missing hai (length `n`, e.g. `[3, 0, 1]` → `2`). `set` use karke missing number nikalo.
3. **Medium:** Ek unsorted array `nums` mein **Longest Consecutive Sequence** ki length nikalo (e.g., `[100, 4, 200, 1, 3, 2]` → `4` kyunki `1,2,3,4`). *Hint: Sirf tab count start karo jab `x - 1` set mein na ho!*

*(Solutions: [solutions.md](./solutions.md))*
