# 02 — HashMap for Complement & Grouping Pattern (Two Sum)

> **Pattern First:** Jab bhi tumhein ek element `x` ke saath uska **partner (`target - x`)** ya **index/metadata** store karna ho — **`dict` (HashMap)** use karo!  
> Golden rule: **"Jo main pehle dekh chuka hoon, use `{value: index}` mein yaad rakho, aur har naye element ke liye poocho: `need = target - x` kya map mein hai?"**

---

## 1. Problem Statement
Ek list of integers `nums` aur ek `target` diya hai (e.g., `nums = [2, 7, 11, 15], target = 9`). Aise do alag indices `[i, j]` return karo jinka sum `target` ho.

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `nums = [2, 7, 11, 15]`, `target = 9`. Output `[0, 1]` (kyunki `2 + 7 = 9`).
- *Brute force:* Har `i` ke liye aage ke sab `j` check karoon (`O(n^2)`).
- *What am I repeating?* Jab main `7` pe khada hoon, toh mujhe bas ye jaanna hai: *"Kya `9 - 7 = 2` pehle aaya tha? Aur agar aaya tha toh kis index pe?"*
- *So I decide:* Sirf `set()` kaafi nahi kyunki mujhe **index** bhi chahiye! Isliye main ek **HashMap (`seen = {}`)** rakhunga jo `{number: index}` store karega.

---

## 3. Plain-English Steps
1. Empty dict `seen = {}` banao (`number -> index`).
2. `enumerate(nums)` se index `i` aur value `num` ke saath loop chalao.
3. `need = target - num` calculate karo.
4. Agar `need` `seen` mein hai → `[seen[need], i]` return karo!
5. Warna `seen[num] = i` store karo (check ke BAAD store karo taaki same element khud se pair na ban jaye!).

---

## 4. Pseudocode
```text
FUNCTION two_sum(nums, target):
    seen = empty map

    FOR i FROM 0 TO length(nums) - 1:
        num = nums[i]
        need = target - num
        IF need IN seen:
            RETURN [seen[need], i]
        seen[num] = i

    RETURN []
```

---

## 5. Dry Run Table
Input: `nums = [3, 2, 4]`, `target = 6`

| `i` | `num` | `need = 6 - num` | `need in seen`? | Action | `seen` after step |
|---|---|---|---|---|---|
| `0` | `3` | `3` | False | Store `3 -> 0` | `{3: 0}` |
| `1` | `2` | `4` | False | Store `2 -> 1` | `{3: 0, 2: 1}` |
| `2` | `4` | `2` | **True** (`seen[2] = 1`) | Return `[1, 2]` | — |

*(Notice: `i=0` pe `need=3` tha, lekin humne pehle check kiya aur baad mein `seen[3]=0` store kiya, isliye `[0, 0]` galat answer nahi aaya!)*

---

## 6. Final Code (Python)
```python
def two_sum(nums, target):
    seen = {}  # value -> index map

    for i, num in enumerate(nums):
        need = target - num

        # Pehle check karo ki partner pehle aa chuka hai ya nahi
        if need in seen:
            return [seen[need], i]

        # Baad mein current element store karo taaki khud se match na ho
        seen[num] = i

    return []


print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
print(two_sum([3, 2, 4], 6))       # [1, 2]
```

---

## 7. Common Mistakes Beginners Make
1. **Pehle poora map bharna, phir check karna:** `[3, 2, 4], target = 6` mein agar pehle map bharoge toh `3 + 3 = 6` self-match ho sakta hai agar `i != seen[need]` check na lagao. Single-pass (check first, store later) sabse safe hai!
2. **Duplicate keys ka dhyan na rakhna** jab indices list return karni ho.
3. **`value -> index` ki jagah `index -> value` store kar dena:** Lookup value (`need`) se karna hai, isliye `need` ko key banana hai!

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **HashMap Complement Lookup (`need = target - x`) & Grouping**
- **3 Similar Problems:**
  1. Subarray Sum Equals K (Prefix sum + HashMap `{prefix_sum: count}`).
  2. Group Anagrams (`{sorted_word: [words]}`).
  3. Isomorphic Strings (2-way character mapping).

---

## 9. Backend Connection
- **In-Memory Caching / Indexing:** Database se aaye `users` list ko `user_by_id = {u["id"]: u for u in users}` mein convert karke `O(1)` join/lookup karna (N+1 query problem solve karne ke liye!).
- **Grouping API Data:** Transactions ko date ya category ke hisaab se group karna (`grouped[category].append(tx)`).

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek list of integers `nums` mein check karo ki kya koi aisa element hai jiska **double (`2 * x`)** ya **half (`x / 2`)** pehle ya baad mein exist karta hai (`[10, 2, 5, 3]` → `True` kyunki `10 = 2 * 5`).
2. **Medium:** List of strings `["eat", "tea", "tan", "ate", "nat", "bat"]` ko **Group Anagrams** mein group karo (`[["eat","tea","ate"], ["tan","nat"], ["bat"]]`).
3. **Medium:** Ek integer array `nums` aur `k` diya hai. Kitne **contiguous subarrays** ka sum exact `k` hai, count karo (`Subarray Sum Equals K`).

*(Solutions: [solutions.md](./solutions.md))*
