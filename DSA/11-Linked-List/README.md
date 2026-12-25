# 11 — Linked List (Dummy Node, Fast-Slow & In-Place Reverse)

---

## 1. Linked List Kya Hai & Array Se Kaise Alag Hai?

- **Array:** Contiguous memory → `arr[i]` `O(1)`, par beech mein insert/delete `O(n)` (shifting!).
- **Linked List:** Nodes memory mein kahin bhi ho sakte hain; har `Node` ke paas `val` aur `next` pointer hota hai.
  - Access `i`-th node: `O(n)` (head se chalna padega).
  - Insert/Delete at known node: **`O(1)`** (sirf `next` pointer badalna hai!).

---

## 2. Core Patterns & Templates

### Pattern A: Dummy Node (`dummy = ListNode(0)`)
- Head insert/delete ke edge cases (`if head is None`) khatam karne ke liye ek fake `dummy` node start mein lagao aur end mein `dummy.next` return karo!

### Pattern B: Fast & Slow Pointers (Tortoise & Hare)
- `slow` 1 step, `fast` 2 steps → **Middle of Linked List** aur **Cycle Detection (`slow == fast`)** `O(1)` space mein!

### Pattern C: 3-Pointer In-Place Reverse
```python
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next   # Agle node ka link bachao
        curr.next = prev  # Link ulta karo
        prev = curr
        curr = nxt
    return prev
```

---

## 3. Top Interview Questions (Easy → Hard)
1. **Easy:** Reverse Linked List, Middle of Linked List, Linked List Cycle, Merge Two Sorted Lists.
2. **Medium:** Remove Nth Node From End, Add Two Numbers, Reorder List.
3. **Hard:** Merge K Sorted Lists, Reverse Nodes in k-Group, LRU Cache (Doubly Linked List + HashMap!).

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Dummy Node:** *"I'll attach a dummy node before the head so edge cases like inserting or deleting at the head are handled uniformly without extra `if` checks."*
- **Fast & Slow / Reverse:** *"To find the middle or detect a cycle in O(1) space, I'll move `slow` by one step and `fast` by two steps. For in-place reversal, I'll track `prev`, `curr`, and `next` pointers."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 206** | Reverse Linked List | Easy | TCS, Infosys, Wipro, Accenture | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
| **LC 876** | Middle of the Linked List | Easy | TCS NQT, Cognizant | Amazon, Microsoft | LeetCode / GFG |
| **LC 141** | Linked List Cycle | Easy | TCS, Infosys, Wipro | Amazon, Microsoft, Apple | LeetCode / NeetCode 150 |
| **LC 21** | Merge Two Sorted Lists | Easy | TCS, Infosys, Accenture | Amazon, Google, Meta | LeetCode / NeetCode 150 |
| **LC 19** | Remove Nth Node From End of List | Medium | TCS Digital, Infosys | Amazon, Meta, Google | LeetCode / NeetCode 150 |
| **LC 146** | LRU Cache | Medium | — | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
