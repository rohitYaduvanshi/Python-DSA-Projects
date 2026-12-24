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
