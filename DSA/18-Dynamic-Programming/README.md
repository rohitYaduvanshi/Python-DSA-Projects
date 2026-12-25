# 18 — Dynamic Programming (Memoization -> Tabulation -> Space Optimization)

---

## 1. DP Kya Hai & Kab Lagti Hai?

Jab recursion mein **same subproblems baar-baar repeat** hote hain (Overlapping Subproblems) aur **optimal substructure** ho:
- **Trigger Words:** *"Count total ways"*, *"Minimum/Maximum cost"*, *"Longest common/increasing..."*, *"Can we partition..."*.

### 4-Step DP Recipe:
1. **State:** `dp[i]` ka matlab kya hai?
2. **Transition:** `dp[i]` pichle states se kaise banega? (e.g., `dp[i] = max(dp[i-1], dp[i-2] + nums[i])`)
3. **Base Case:** `dp[0]`, `dp[1]`
4. **Optimize:** Recursion (`O(2^n)`) → Memoization (`@lru_cache`) → Bottom-Up Tabulation (`O(n)` space) → Rolling Variables (`O(1)` space!).

---

## 2. Core Template (`House Robber` — `O(n)` Time, `O(1)` Space)

```python
def rob(nums):
    prev2, prev1 = 0, 0
    for money in nums:
        curr = max(prev1, prev2 + money)  # Skip vs Rob
        prev2, prev1 = prev1, curr
    return prev1
```

---

## 3. Top Interview Questions (Easy → Hard)
1. **Easy:** Climbing Stairs, Min Cost Climbing Stairs, Fibonacci.
2. **Medium:** House Robber, Coin Change, Longest Increasing Subsequence (LIS), Unique Paths, Partition Equal Subset Sum.
3. **Hard:** Edit Distance, Longest Common Subsequence (LCS) / Knapsack variants.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Why DP:** *"A plain recursive solution recomputes the same subproblems repeatedly in O(2ⁿ) time. By caching results (top-down memoization) or building a bottom-up table, we solve each state once in O(n) time."*
- **Space Optimization:** *"Since `dp[i]` only depends on the previous one or two states, I can replace the full `dp` array with two rolling variables to bring space down from O(n) to O(1)."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 70** | Climbing Stairs | Easy | TCS NQT, Infosys, Wipro, Accenture | Amazon, Google, Adobe | LeetCode / GFG |
| **LC 198** | House Robber | Medium | TCS Digital, Infosys PP | Amazon, Google, Airbnb | LeetCode / NeetCode 150 |
| **LC 322** | Coin Change | Medium | TCS Prime, Infosys PP | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
| **LC 300** | Longest Increasing Subsequence | Medium | Infosys PP | Amazon, Microsoft, Google | LeetCode / NeetCode 150 |
| **LC 1143** | Longest Common Subsequence | Medium | TCS Prime | Amazon, Google | LeetCode / NeetCode 150 |
| **LC 72** | Edit Distance | Medium | — | Google, Amazon, Microsoft | LeetCode / NeetCode 150 |
