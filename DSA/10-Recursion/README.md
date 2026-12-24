# 10 — Recursion (Base Case, Call Stack & Subproblems)

---

## 1. Recursion Kya Hai & Python Mein Kaise Kaam Karta Hai?

- Jab ek function khud ko **chhote input** pe call karta hai, toh use Recursion kehte hain.
- **Python Call Stack:** Har recursive call RAM mein ek **Stack Frame** banata hai (`O(depth)` space). Python ki default recursion limit `1000` hoti hai (`sys.getrecursionlimit()`).
- **3 Golden Rules:**
  1. **Base Case:** Sabse chhota input jahan recursion rukta hai.
  2. **Leap of Faith:** Maan lo `solve(smaller)` bilkul sahi answer laakar dega.
  3. **Self Work:** Current step ko `small_ans` ke saath combine karo.

---

## 2. Core Patterns & Templates

### Pattern A: Index-Based Recursion (Zero Slice Copy!)
- `arr[1:]` ki jagah `idx + 1` pass karo taaki extra `O(n^2)` copy memory na lage!
```python
def is_sorted(arr, idx=0):
    if idx >= len(arr) - 1:
        return True
    if arr[idx] > arr[idx + 1]:
        return False
    return is_sorted(arr, idx + 1)
```

### Pattern B: Include / Exclude (Subsequences)
- Har element pe 2 choices: *"Isko lo"* ya *"Isko chhodo"*.

---

## 3. Kahan Use Karein & Top Interview Questions
- **Trigger Words:** *"Subsets"*, *"Subsequences"*, *"Tree traversal"*, *"Divide & Conquer"*, *"Nested JSON/Folders"*.
- **Questions:** Power(x, n), Reverse Array/String, All Subsequences, Permutations, Merge Sort, Tower of Hanoi.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Recursive Structure:** *"I'll define a clear base case for the smallest input, assume the recursive call solves the smaller subproblem correctly, and combine it with the current step."*
- **Space & Slicing:** *"Instead of slicing the array (`arr[1:]`), which creates O(n²) total copies, I'll pass the index `idx` so the extra memory is just O(n) for the call stack."*
