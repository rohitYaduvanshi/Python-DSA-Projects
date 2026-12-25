# 06 — Two Pointers Pattern (O(n) Time, O(1) Space)

---

## 1. Two Pointers Kya Hai & Kaise Kaam Karta Hai?

Ek hi array/string pe **2 index variables** (`left`/`right` ya `slow`/`fast`) ek saath move karte hain — isse nested `for` loop (`O(n^2)`) ki zaroorat khatam ho jati hai aur extra memory bhi nahi lagti (`O(1)` space)!

### Do Main Shapes:
1. **Opposite Ends (`left = 0, right = n - 1`):** Dono corners se center ki taraf aate hain.
2. **Fast & Slow (`slow = 0, fast = 0`):** `fast` aage scan karta hai, `slow` valid element likhne ki position track karta hai.

---

## 2. Core Templates

```python
# Shape 1: Sorted Pair Sum (Opposite Ends)
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1   # Sum badhane ke liye left aage
        else:
            right -= 1  # Sum kam karne ke liye right peeche
    return []

# Shape 2: Move Zeroes In-Place (Fast & Slow)
def move_zeroes(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
```

---

## 3. Kahan Use Karein & Interview Benefit
- **Trigger Words:** *"Sorted array"*, *"pair/triplet with target sum"*, *"palindrome"*, *"remove duplicates in-place"*, *"O(1) extra space"*.
- **Interview Benefit:** Sorted array mein `O(n^2)` nested loop ko **`O(n)` Time & `O(1)` Space** mein laata hai (HashMap ke bina!).

---

## 4. Top Interview Questions (Easy → Hard)
1. **Easy:** Valid Palindrome, Move Zeroes, Remove Duplicates from Sorted Array, Reverse String.
2. **Medium:** Two Sum II, 3Sum, Container With Most Water, Sort Colors (Dutch National Flag).
3. **Hard:** Trapping Rain Water.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Why Two Pointers:** *"Since the input is sorted (or we're checking symmetry/in-place movement), I can place two pointers at both ends and move them inward based on the current sum, reducing O(n²) to O(n) time and O(1) extra space."*
- **Fast & Slow:** *"To modify the array in-place while preserving order, I'll use a slow write pointer and a fast scan pointer in a single O(n) pass."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 125** | Valid Palindrome | Easy | TCS NQT, Wipro, Accenture | Meta, Microsoft, Amazon | LeetCode / NeetCode 150 |
| **LC 26** | Remove Duplicates from Sorted Array | Easy | TCS, Infosys, Cognizant | Microsoft, Google | LeetCode / GFG |
| **LC 344** | Reverse String | Easy | Wipro, Accenture, Capgemini | Amazon, Adobe | LeetCode / GFG |
| **LC 167** | Two Sum II (Input Array Is Sorted) | Medium | Infosys, TCS Digital | Amazon, Microsoft | LeetCode / NeetCode 150 |
| **LC 15** | 3Sum | Medium | TCS Prime, Infosys PP | Amazon, Google, Meta | LeetCode / NeetCode 150 |
| **LC 11** | Container With Most Water | Medium | Infosys PP | Amazon, Google, Flipkart | LeetCode / NeetCode 150 |
| **LC 75** | Sort Colors (Dutch National Flag) | Medium | TCS Digital, Wipro | Microsoft, Amazon, Adobe | LeetCode / GFG |
