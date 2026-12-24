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
