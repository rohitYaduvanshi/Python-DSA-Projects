# 16 — Backtracking (Choose -> Explore -> Un-choose)

---

## 1. Backtracking Kya Hai & Kaise Kaam Karta Hai?

Jab tumhein **saare possible valid combinations / subsets / permutations** try karne hon, aur galat raaste pe aate hi **wapas mudna (backtrack)** ho:
1. **Choose:** Element `path` mein add karo (ya `visited` mark karo).
2. **Explore:** Recursive call se aage badho.
3. **Un-choose:** `path.pop()` karo taaki agla branch clean state se shuru ho!

---

## 2. Core Template (`O(2^n)` / `O(n!)` — Constraints `n <= 20`)

```python
def subsets(nums):
    res = []
    def backtrack(idx, path):
        if idx == len(nums):
            res.append(path[:])  # Copy zaroori hai!
            return
        # Include
        path.append(nums[idx])
        backtrack(idx + 1, path)
        path.pop()  # Un-choose
        # Exclude
        backtrack(idx + 1, path)
    backtrack(0, [])
    return res
```

---

## 3. Kahan Use Karein & Top Interview Questions
- **Trigger Words:** *"Return all..."*, *"subsets"*, *"permutations"*, *"combinations"*, *"N-Queens"*, *"Sudoku"*, *"Word Search"*.
- **Common Mistake:** `res.append(path)` likhna `res.append(path[:])` ki jagah (saari entries empty `[]` ho jayengi kyunki reference append hota hai!).

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Backtracking Flow:** *"Since we need to generate all valid combinations and `n` is small, I'll use backtracking: choose an option, recurse to explore further, and undo the choice (`pop`) before trying the next branch."*
- **Copy Note:** *"When saving a valid path, I'll append a shallow copy (`path[:]`) rather than the list reference itself so later mutations don't overwrite earlier results."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 78** | Subsets | Medium | TCS Prime, Infosys PP | Amazon, Meta, Google | LeetCode / NeetCode 150 |
| **LC 39** | Combination Sum | Medium | Infosys PP | Amazon, Airbnb, Microsoft | LeetCode / NeetCode 150 |
| **LC 46** | Permutations | Medium | Infosys, TCS Digital | Amazon, Microsoft, Google | LeetCode / NeetCode 150 |
| **LC 79** | Word Search | Medium | — | Amazon, Microsoft, Bloomberg | LeetCode / NeetCode 150 |
| **LC 51** | N-Queens | Hard | — | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
