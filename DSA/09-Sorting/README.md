# 09 — Sorting Algorithms & Interval Patterns

---

## 1. Sorting Kya Hai & Python Mein Kaise Kaam Karta Hai?

- Data ko ascending/descending order mein lagane se **hidden patterns** saamne aa jaate hain (duplicates saath aate hain, intervals order mein lagte hain, Two Pointers / Binary Search chal sakta hai!).
- **Python Built-in (`sort()` / `sorted()`):** Python **Timsort** use karta hai (Merge Sort + Insertion Sort ka hybrid) → **`O(n log n)` worst case**, stable!

---

## 2. Core Patterns

| Algorithm | Best | Average | Worst | Space | Kab Bolein Interview Mein? |
|---|---|---|---|---|---|
| Insertion Sort | `O(n)` | `O(n^2)` | `O(n^2)` | `O(1)` | Nearly sorted / tiny array |
| Merge Sort | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` | Guaranteed `O(n log n)` + Stable / Linked List |
| Quick Sort | `O(n log n)` | `O(n log n)` | `O(n^2)` | `O(log n)` | Fast in-place average sort |
| Heap Sort | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(1)` | Guaranteed `O(n log n)` + `O(1)` space |

### Interval Merge Pattern (`O(n log n)`)
```python
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

---

## 3. Kahan Use Karein & Top Interview Questions
- **Trigger Words:** *"Merge intervals"*, *"meeting rooms"*, *"Kth largest"*, *"sort colors"*.
- **Questions:** Merge Intervals, Insert Interval, Non-overlapping Intervals, Sort Colors (Dutch Flag), Kth Largest Element.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Sorting Choice:** *"Python's built-in `sort()` uses Timsort, which is a stable O(n log n) hybrid of Merge Sort and Insertion Sort. If we need strict O(1) extra space with guaranteed O(n log n) time, Heap Sort is the right choice."*
- **Intervals:** *"If I sort the intervals by start time first, any overlapping intervals become adjacent, allowing me to merge them in a single O(n) pass."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 88** | Merge Sorted Array | Easy | TCS, Infosys, Wipro | Meta, Microsoft, Amazon | LeetCode / GFG |
| **LC 56** | Merge Intervals | Medium | Infosys, Accenture | Google, Amazon, Microsoft | LeetCode / NeetCode 150 |
| **LC 57** | Insert Interval | Medium | — | Google, Meta, LinkedIn | LeetCode / NeetCode 150 |
| **LC 435** | Non-overlapping Intervals | Medium | Infosys PP | Amazon, Google | LeetCode / NeetCode 150 |
| **LC 215** | Kth Largest Element in an Array | Medium | TCS Digital, Infosys | Amazon, Meta, Microsoft | LeetCode / GFG |
