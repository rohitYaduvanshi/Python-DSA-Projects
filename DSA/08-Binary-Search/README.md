# 08 — Binary Search (`O(log n)` Search & Search on Answer)

---

## 1. Binary Search Kya Hai & Kaise Kaam Karta Hai?

Sorted search space mein har step pe **beech (`mid`)** check karo aur **aadha hissa discard** kar do!  
`10,00,000` elements mein bhi sirf **~20 steps** lagte hain (`log₂(10^6) ≈ 20`)!

---

## 2. Core Patterns & Templates

### Pattern A: Classic Binary Search
```python
def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

### Pattern B: Binary Search on Answer (Medium/Hard Favorite!)
- **Kaise Kaam Karta Hai:** Jab answer ek monotonic range `[min_ans, max_ans]` mein ho (*"minimum speed/capacity jisse kaam ho jaye"*), toh `mid` ko test karo `is_possible(mid)`:
  - Agar `mid` pe kaam ho gaya, toh aur chhota answer dhoondho (`high = mid - 1`)!

---

## 3. Kahan Use Karein & Interview Benefit
- **Trigger Words:** *"Sorted array"*, *"O(log n)"*, *"first/last occurrence"*, *"rotated sorted array"*, *"minimize the maximum"*, *"koko eating bananas"*.
- **Interview Benefit:** `O(n)` linear scan ko **`O(log n)`** kar deta hai (`10^9` tak ke constraints mein bhi pass!).

---

## 4. Top Interview Questions (Easy → Hard)
1. **Easy:** Binary Search, Search Insert Position, Sqrt(x).
2. **Medium:** First & Last Position of Element, Search in Rotated Sorted Array, Find Peak Element, Koko Eating Bananas.
3. **Hard:** Median of Two Sorted Arrays, Allocate Minimum Pages.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Classic Binary Search:** *"Because the search space is sorted, I can check the middle element and eliminate half of the remaining elements at each step, giving O(log n) time and O(1) space."*
- **Binary Search on Answer:** *"The feasibility condition is monotonic—if a capacity `X` works, anything larger also works—so I can binary search over the answer range instead of brute-forcing every value."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 704** | Binary Search | Easy | TCS, Infosys, Wipro | Amazon, Microsoft | LeetCode / NeetCode 150 |
| **LC 35** | Search Insert Position | Easy | TCS NQT, Accenture | Amazon, Google | LeetCode / GFG |
| **LC 69** | Sqrt(x) | Easy | Wipro, Cognizant | Microsoft, Apple | LeetCode / GFG |
| **LC 34** | Find First and Last Position of Element | Medium | TCS Digital, Infosys | Amazon, Meta, Google | LeetCode / GFG |
| **LC 33** | Search in Rotated Sorted Array | Medium | TCS Prime, Infosys PP | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
| **LC 153** | Find Minimum in Rotated Sorted Array | Medium | Infosys PP | Amazon, Microsoft | LeetCode / NeetCode 150 |
| **LC 875** | Koko Eating Bananas | Medium | — | Google, Amazon, Airbnb | LeetCode / NeetCode 150 |
| **LC 4** | Median of Two Sorted Arrays | Hard | — | Google, Amazon, Microsoft | LeetCode / NeetCode 150 |
