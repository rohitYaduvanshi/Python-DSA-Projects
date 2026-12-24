# 07 — Hashing (`set` & `dict`) — O(1) Lookup Powerhouse

---

## 1. Hashing Kya Hai & Python Mein Kaise Kaam Karta Hai?

- **Internal Working:** Python mein `set` aur `dict` **Hash Table** pe chalte hain. Jab tum `key` dete ho, Python `hash(key)` calculate karke seedha memory slot pe jump karta hai → **Average `O(1)`** lookup, insert, delete!
- **List vs Set/Dict:** `x in my_list` poore `n` elements scan karta hai (**`O(n)`**). `x in my_set` seedha bucket check karta hai (**`O(1)`**)!
- **Key Rule:** `dict` key aur `set` elements **immutable (hashable)** hone chahiye (`int`, `str`, `tuple` ✅; `list`, `dict` ❌).

---

## 2. Core Patterns & Templates

### Pattern A: Seen Set (`O(1)` Duplicate / Membership Check)
```python
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```

### Pattern B: Complement HashMap (`value -> index`)
```python
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if (target - x) in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []
```

### Pattern C: Prefix Sum + HashMap (`Subarray Sum Equals K`)
- Har step pe `curr_sum - k` map mein check karo (`O(n)`!).

---

## 3. Kahan Use Karein & Interview Benefit
- **Trigger Words:** *"Unsorted array pair sum"*, *"duplicates"*, *"frequency"*, *"anagrams"*, *"subarray sum = K"*, *"longest consecutive sequence"*.
- **Interview Benefit:** **Time vs Space Tradeoff** ka sabse bada weapon — `O(n)` memory dekar `O(n^2)` time ko **`O(n)`** bana deta hai!

---

## 4. Top Interview Questions (Easy → Hard)
1. **Easy:** Two Sum, Contains Duplicate, Valid Anagram, Intersection of Two Arrays.
2. **Medium:** Group Anagrams, Top K Frequent Elements, Subarray Sum Equals K, Longest Consecutive Sequence.
3. **Hard:** Longest Substring with At Most K Distinct Characters.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Set/Dict vs List:** *"Checking membership in a list takes O(n) linear scan, so I'll trade O(n) extra space for a hash set or dictionary, which gives O(1) average lookup and brings the total time down to O(n)."*
- **Two Sum Explanation:** *"As I iterate, I compute `need = target - num` and check if it's already in my hash map before inserting the current element so an element never pairs with itself."*
