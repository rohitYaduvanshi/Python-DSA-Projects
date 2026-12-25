# 04 — Arrays (Python `list` vs `tuple` vs `array` & Core Patterns)

---

## 1. Array Kya Hai & Python Mein Kaise Kaam Karta Hai?

- **Classic Array:** Contiguous (lagatar) memory blocks mein **same data type** ke elements store karta hai. Index `i` ka address `base + i * size` se **1 step (`O(1)`)** mein milta hai!
- **Python `list` (Dynamic Array):** Python ki `list` ek **dynamic array of object references (pointers)** hai. Isliye isme mixed types `[1, "hi", 3.5]` aa sakte hain, aur full hone par Python automatically **size double (~1.125x)** karke naye memory block mein copy karta hai (Amortized `O(1)` append).
- **Python `tuple` (Immutable Array):** `tuple` bhi contiguous memory mein pointers rakhta hai, par **change nahi ho sakta** — isliye `list` se thoda **kam memory** leta hai, fast iterate hota hai, aur `dict`/`set` ki **key** ban sakta hai!
- **Python `array.array`:** Strict same-type C-style array (`array('i', [1, 2, 3])`) — memory tight ho toh use hota hai.

| Operation | Python `list` | Python `tuple` | Kyun? |
|---|---|---|---|
| Access `a[i]` | `O(1)` | `O(1)` | Direct index math |
| Append `a.append(x)` | `O(1)` amortized | N/A | End mein add |
| Insert/Pop at front `pop(0)` | `O(n)` | N/A | Saare elements shift hote hain |
| Search `x in a` | `O(n)` | `O(n)` | Linear scan |

---

## 2. Core Patterns & Templates

### Pattern A: Running Best / Kadane's Algorithm (`O(n)` Time, `O(1)` Space)
- **Kaise Kaam Karta Hai:** Ek pass mein `curr` aur `best` track karo; negative sum (`curr < 0`) ko aage le jaane ke bajay `0` reset karo.
```python
def max_subarray(nums):
    best = nums[0]
    curr = 0
    for x in nums:
        curr += x
        best = max(best, curr)
        if curr < 0:
            curr = 0
    return best
```

### Pattern B: Prefix Sum (`O(n)` Build, `O(1)` Query)
- **Kaise Kaam Karta Hai:** `prefix[i]` mein `0..i-1` ka sum store karo → range `[L, R]` ka sum = `prefix[R+1] - prefix[L]`.

### Pattern C: Sliding Window (`O(n)`)
- **Kaise Kaam Karta Hai:** `[left..right]` window expand aur shrink karo — har element max 2 baar visit hota hai.

---

## 3. Kahan Use Karein & Interview Benefit
- **Trigger Words:** *"Contiguous subarray"*, *"range sum"*, *"max/min/second largest"*, *"rotate array"*, *"in-place"*.
- **Interview Benefit:** Nested loop `O(n^2)` / `O(n^3)` solutions ko Prefix Sum, Kadane's ya Sliding Window se **`O(n)`** bana deta hai.

---

## 4. Top Interview Questions (Easy → Hard)
1. **Easy:** Second Largest Element, Check if Sorted, Move Zeroes to End, Rotate Array by K.
2. **Medium:** Maximum Subarray (Kadane's), Best Time to Buy & Sell Stock, Product of Array Except Self, Subarray Sum Equals K.
3. **Hard:** Trapping Rain Water, Maximum Product Subarray.

---

## 5. Common Mistakes
- `max_val = 0` se initialize karna (negative arrays `[-5, -2]` pe fail hota hai — `arr[0]` ya `float('-inf')` lo).
- Loop ke andar `pop(0)` / `insert(0, x)` use karna (`O(n^2)` ban jata hai!).

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Array vs List vs Tuple:** *"In Python, a `list` is a dynamic array of object references that resizes automatically, giving O(1) index access and amortized O(1) appends, whereas a `tuple` is immutable, uses slightly less memory, and can be used as a dictionary key."*
- **Choosing a Pattern:** *"Since we need a contiguous subarray result without extra space, I'll start with the brute force O(n²) approach and then optimize it to O(n) time and O(1) space using Kadane's algorithm / Sliding Window."*
- **Trade-off Line:** *"I avoid `pop(0)` or `insert(0, x)` inside loops because shifting elements makes it O(n), which would degrade the overall solution to O(n²)."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 121** | Best Time to Buy and Sell Stock | Easy | TCS, Infosys, Wipro, Accenture | Amazon, Google, Microsoft | LeetCode / GFG |
| **LC 169** | Majority Element | Easy | TCS NQT, Cognizant, Capgemini | Amazon, Microsoft, Adobe | LeetCode / GFG |
| **LC 283** | Move Zeroes | Easy | Infosys, Wipro, Accenture | Facebook/Meta, Microsoft | LeetCode / GFG |
| **LC 189** | Rotate Array | Medium | TCS Digital, Infosys, Cognizant | Amazon, Microsoft | LeetCode / GFG |
| **LC 53** | Maximum Subarray (Kadane's) | Medium | TCS Prime, Infosys PP, Wipro | Amazon, Google, Microsoft | LeetCode / GFG |
| **LC 238** | Product of Array Except Self | Medium | TCS Digital, Infosys | Amazon, Flipkart, Uber | LeetCode / NeetCode 150 |
| **LC 56** | Merge Intervals | Medium | Infosys, Accenture | Google, Amazon, Microsoft | LeetCode / NeetCode 150 |
| **LC 42** | Trapping Rain Water | Hard | TCS Prime (rare) | Amazon, Google, Goldman Sachs | LeetCode / GFG |
