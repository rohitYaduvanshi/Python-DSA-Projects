# 13 — Queues & Monotonic Deque (`collections.deque`)

---

## 1. Queue Kya Hai & Python Mein Kaise Use Karein?

- **FIFO (First-In, First-Out):** Jo pehle aaya, wahi pehle niklega (jaise ticket counter ki line ya background job queue).
- **Python Trap:** `list.pop(0)` mat use karo (`O(n)` shifting hoti hai!). Hamesha **`collections.deque`** use karo jahan `append()` aur `popleft()` dono **`O(1)`** hain!

---

## 2. Core Patterns & Templates

### Pattern A: BFS / Level-Order Processing
```python
from collections import deque

def bfs_template(start):
    q = deque([start])
    visited = {start}
    while q:
        node = q.popleft()
        # Process node & push unvisited neighbors
```

### Pattern B: Monotonic Deque (`Sliding Window Maximum`)
- Deque mein indices decreasing order mein rakho; front pe hamesha current window ka maximum rehta hai (`O(n)` total!).

---

## 3. Kahan Use Karein & Top Interview Questions
- **Trigger Words:** *"Level order"*, *"Shortest path (unweighted)"*, *"Sliding window maximum"*, *"Task scheduler"*, *"Stream"*.
- **Questions:** Implement Queue using Stacks, Moving Average from Data Stream, Rotting Oranges (BFS), Sliding Window Maximum.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Why `deque`:** *"In Python, `list.pop(0)` takes O(n) because of element shifting, so I'll use `collections.deque` to get O(1) `append` and `popleft` operations."*
- **BFS / Sliding Window:** *"For level-by-level processing or maintaining a sliding window maximum in O(n), a double-ended queue lets us efficiently pop from both ends."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 232** | Implement Queue using Stacks | Easy | TCS, Infosys, Wipro | Amazon, Microsoft | LeetCode / GFG |
| **LC 933** | Number of Recent Calls | Easy | Cognizant | Google, Bloomberg | LeetCode |
| **LC 994** | Rotting Oranges (BFS) | Medium | TCS Prime, Infosys PP | Amazon, Microsoft, Flipkart | LeetCode / NeetCode 150 |
| **LC 239** | Sliding Window Maximum (Deque) | Hard | — | Amazon, Google, Uber | LeetCode / NeetCode 150 |
