# 03 — Frequency Counting & Sorting Basics Pattern

> **Pattern First:** Jab bhi **"kitni baar aaya"**, **"anagram"**, ya **"most frequent"** poocha jaye → **Frequency Map (`dict`)** banao. Aur jab order matter kare (intervals, closest elements) → pehle **Sort** karo!

---

## 1. Problem Statement
Do strings `s` aur `t` di gayi hain (e.g., `"anagram"` aur `"nagaram"`). Check karo ki kya `t`, `s` ka **Valid Anagram** hai (matlab dono mein exact same characters exact same count mein hain).

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input do strings `s` aur `t`. Output `True` ya `False`.
- *Quick Guard Clause:* Agar `len(s) != len(t)`, toh anagram ho hi nahi sakta → turant `False`!
- *Then I notice:* Ek tarika hai dono ko `sort()` karke compare karna (`O(n log n)`). Doosra aur fast tarika (`O(n)`) hai **Frequency Counting**!
- *So I decide:* Ek dictionary `freq = {}` banaunga. `s` ke har character ke liye count `+1` karunga, aur `t` ke har character ke liye `-1` karunga!
- *Check:* Agar dono strings mein exact same characters aur counts hain, toh end mein har character ka count `0` hona chahiye!

---

## 3. Plain-English Steps
1. Agar `len(s) != len(t)` → `False` return karo.
2. Ek empty dictionary `freq = {}` banao.
3. `s` ke har character `ch` ke liye `freq[ch] = freq.get(ch, 0) + 1`.
4. `t` ke har character `ch` ke liye:
   - Agar `ch` `freq` mein nahi hai ya `freq[ch] == 0` hai → `False` return karo.
   - Warna `freq[ch] -= 1`.
5. Loop ke baad `True` return karo.

---

## 4. Pseudocode
```text
FUNCTION is_anagram(s, t):
    IF length(s) != length(t):
        RETURN FALSE

    freq = empty map
    FOR EACH ch IN s:
        freq[ch] = freq.get(ch, 0) + 1

    FOR EACH ch IN t:
        IF ch NOT IN freq OR freq[ch] == 0:
            RETURN FALSE
        freq[ch] = freq[ch] - 1

    RETURN TRUE
```

---

## 5. Dry Run Table
Input: `s = "cat"`, `t = "tac"`

| Phase | Char | `freq` map |
|---|---|---|
| Build from `s` | `'c'` | `{'c': 1}` |
| Build from `s` | `'a'` | `{'c': 1, 'a': 1}` |
| Build from `s` | `'t'` | `{'c': 1, 'a': 1, 't': 1}` |
| Subtract `t` | `'t'` | `{'c': 1, 'a': 1, 't': 0}` |
| Subtract `t` | `'a'` | `{'c': 1, 'a': 0, 't': 0}` |
| Subtract `t` | `'c'` | `{'c': 0, 'a': 0, 't': 0}` |

Return: **`True`**.

---

## 6. Final Code (Python)
```python
def is_anagram(s, t):
    # Guard clause: alag length wali strings anagram nahi ho sakti
    if len(s) != len(t):
        return False

    freq = {}
    # Step 1: s ke har character ki frequency count karo
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    # Step 2: t ke characters se count ghatate jao
    for ch in t:
        if freq.get(ch, 0) == 0:
            return False  # Extra character mila ya count zyada hai
        freq[ch] -= 1

    return True


print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
```

---

## 7. Common Mistakes Beginners Make
1. **`len(s) != len(t)` check bhool jana:** `"ab"` aur `"a"` mein agar sirf `s` ke characters check karo toh bug aa sakta hai.
2. **Direct `freq[ch] += 1` likhna bina `freq.get(ch, 0)` ke:** `KeyError` aayega jab pehli baar koi character aaye!
3. **Selection/Bubble sort bhool kar sirf `.sort()` pe depend rehna:** Interview mein basic sorting (e.g., Bubble / Selection / Insertion / Merge Sort) ka logic bhi poochha jata hai.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Frequency Counting (`dict`) & Sort-First Comparison**
- **3 Similar Problems:**
  1. First unique (non-repeating) character in a string.
  2. Majority element (jo `> n/2` baar aaye).
  3. Find if two arrays contain the same elements with same counts.

---

## 9. Backend Connection
- **Log Analysis / Analytics:** API logs mein kaunsa endpoint sabse zyada hit ho raha hai (`hits[endpoint] += 1`).
- **E-commerce Search & Sorting:** Products ko price/rating ke hisaab se sort karna, ya cart mein duplicate items ko merge karke quantity badhana (`cart[item_id] += qty`).

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek string `s` mein pehla **non-repeating character** ka index return karo (nahi mile toh `-1`).
2. **Easy-Medium:** Ek integer array `nums` ko **Selection Sort** (ya Bubble Sort) se ascending order mein sort karo (bina `.sort()` ke).
3. **Medium:** Ek list of numbers `nums` mein sabse zyada baar aane wala element (**Most Frequent Element**) return karo.

*(Solutions: [solutions.md](./solutions.md))*
