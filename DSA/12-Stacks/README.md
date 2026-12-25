# 12 — Stacks & Monotonic Stack Pattern

---

## 1. Stack Kya Hai & Python Mein Kaise Use Karein?

- **LIFO (Last-In, First-Out):** Jo sabse aakhir mein gaya, wahi sabse pehle niklega (jaise plates ka stack ya browser Back button).
- **Python Implementation:** Normal `list` hi Stack hai → `stack.append(x)` (`O(1)`) aur `stack.pop()` (`O(1)`), top element `stack[-1]`.

---

## 2. Core Patterns & Templates

### Pattern A: Matching / Undo (`Valid Parentheses`)
- Opening bracket push karo, closing bracket aaye toh `stack.pop()` se match karo.

### Pattern B: Monotonic Stack (`Next Greater / Next Smaller Element`)
- **Kaise Kaam Karta Hai:** Stack mein elements decreasing (ya increasing) order mein rakho. Jab koi bada element `val` aaye, toh stack se sab chhote elements pop karo — `val` hi un sabka **Next Greater** hai (`O(n)` instead of `O(n^2)`)!
```python
def next_greater_elements(nums):
    ans = [-1] * len(nums)
    stack = []  # indices store karte hain
    for i, val in enumerate(nums):
        while stack and nums[stack[-1]] < val:
            ans[stack.pop()] = val
        stack.append(i)
    return ans
```

---

## 3. Kahan Use Karein & Top Interview Questions
- **Trigger Words:** *"Next greater/smaller"*, *"Daily temperatures"*, *"Valid brackets"*, *"Histogram"*, *"Undo"*.
- **Questions:** Valid Parentheses, Min Stack, Daily Temperatures, Next Greater Element, Largest Rectangle in Histogram.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Brackets / Matching:** *"Since the most recently opened bracket must be closed first (LIFO), a stack is the natural fit, giving O(n) time and O(n) space."*
- **Monotonic Stack:** *"Instead of scanning right with a nested loop in O(n²), I'll maintain a decreasing monotonic stack of indices; whenever a larger element arrives, it resolves all smaller elements waiting on the stack in O(n) total time."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 20** | Valid Parentheses | Easy | TCS NQT, Infosys, Wipro, Accenture | Amazon, Google, Microsoft | LeetCode / GFG |
| **LC 155** | Min Stack | Medium | Infosys, Cognizant | Amazon, Bloomberg, Google | LeetCode / NeetCode 150 |
| **LC 739** | Daily Temperatures | Medium | TCS Prime | Amazon, Google, Meta | LeetCode / NeetCode 150 |
| **LC 496** | Next Greater Element I | Easy | TCS Digital, Wipro | Amazon, Microsoft | LeetCode / GFG |
| **LC 84** | Largest Rectangle in Histogram | Hard | — | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
