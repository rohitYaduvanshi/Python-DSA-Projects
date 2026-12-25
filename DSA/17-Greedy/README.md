# 17 — Greedy Pattern (Local Best -> Global Best)

---

## 1. Greedy Kya Hai & DP Se Kaise Alag Hai?

- **Greedy:** Har step pe **abhi ka sabse best (local optimal)** faisla lo, bina peeche dekhe! Zyadatar problems mein pehle **Sort** karna padta hai (`O(n log n)`).
- **Greedy vs DP:** Agar local best choice kabhi-kabhi galat final answer de (jaise Coin Change with `[1, 3, 4]` for target `6` → Greedy `4+1+1` = 3 coins, par DP `3+3` = 2 coins!), toh wahan **DP** lagti hai!

---

## 2. Core Template (`Jump Game` — `O(n)` Time, `O(1)` Space)

```python
def can_jump(nums):
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False  # Yahan tak pahunch hi nahi sakte
        max_reach = max(max_reach, i + jump)
    return True
```

---

## 3. Kahan Use Karein & Top Interview Questions
- **Trigger Words:** *"Minimum number of meetings/platforms"*, *"maximum profit/tasks"*, *"can reach end"*, *"fractional knapsack"*.
- **Questions:** Assign Cookies, Jump Game I & II, Gas Station, Merge Intervals, Activity Selection / Non-overlapping Intervals.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Greedy Justification:** *"At each step, making the locally optimal choice—after sorting if needed—leads directly to the global optimum without revisiting earlier decisions, giving us O(n) or O(n log n) time and O(1) space."*
- **Greedy vs DP:** *"Unlike DP, we don't need to explore all subproblems here because we can prove no earlier choice needs to be undone."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 455** | Assign Cookies | Easy | TCS, Wipro | Amazon | LeetCode / GFG |
| **LC 55** | Jump Game | Medium | TCS Digital, Infosys PP | Amazon, Microsoft, Google | LeetCode / NeetCode 150 |
| **LC 45** | Jump Game II | Medium | Infosys PP | Amazon, Google | LeetCode / NeetCode 150 |
| **LC 134** | Gas Station | Medium | — | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
