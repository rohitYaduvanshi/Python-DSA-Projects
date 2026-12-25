# 14 — Trees (Binary Tree, BST, DFS & BFS)

---

## 1. Tree Kya Hai & Kaise Kaam Karta Hai?

- Ek **hierarchical (parent -> children)** data structure jisme koi cycle nahi hoti.
- **Binary Tree:** Har node ke max 2 children (`left`, `right`).
- **BST (Binary Search Tree):** `left < root < right` → sorted order (`Inorder` traversal sorted array deta hai!) aur average search `O(log n)`.

---

## 2. Core Patterns & Templates

### Pattern A: DFS (Recursion — Postorder is King!)
- **Kaise Sochein:** *"Agar mujhe `left` subtree aur `right` subtree ka answer mil jaye, toh main current `root` pe kya return karunga?"*
```python
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### Pattern B: BFS (Level Order Traversal with Queue)
```python
from collections import deque

def level_order(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):  # Current level ke exact nodes
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        res.append(level)
    return res
```

---

## 3. Top Interview Questions (Easy → Hard)
1. **Easy:** Max Depth of Binary Tree, Invert Binary Tree, Same Tree, Diameter of Binary Tree.
2. **Medium:** Level Order Traversal, Validate BST, Lowest Common Ancestor (LCA), Right Side View.
3. **Hard:** Serialize & Deserialize Binary Tree, Binary Tree Maximum Path Sum.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **DFS vs BFS:** *"I'll use recursive DFS when the answer at a node depends on its left and right subtrees—like height or diameter—and BFS with a queue when I need level-by-level order. Both run in O(n) time."*
- **BST Property:** *"Because a Binary Search Tree satisfies `left < root < right`, an inorder traversal gives sorted elements, and search runs in O(h) where `h` is the tree height."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 104** | Maximum Depth of Binary Tree | Easy | TCS, Infosys, Wipro | Amazon, Google, LinkedIn | LeetCode / NeetCode 150 |
| **LC 226** | Invert Binary Tree | Easy | Infosys, Accenture | Google, Amazon | LeetCode / NeetCode 150 |
| **LC 543** | Diameter of Binary Tree | Easy | TCS Digital, Infosys | Amazon, Meta, Google | LeetCode / NeetCode 150 |
| **LC 102** | Binary Tree Level Order Traversal | Medium | TCS Prime, Infosys PP | Amazon, Microsoft, Meta | LeetCode / NeetCode 150 |
| **LC 98** | Validate Binary Search Tree | Medium | Infosys PP | Amazon, Microsoft, Bloomberg | LeetCode / NeetCode 150 |
| **LC 236** | Lowest Common Ancestor of a Binary Tree | Medium | — | Amazon, Meta, Google | LeetCode / GFG |
