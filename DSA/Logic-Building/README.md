# 🧠 DSA Logic Building Guide

How to go from **"I don't know where to start"** to **"I know which pattern fits this problem"** — step by step.

---

## 1. The 5-Step Logic Building Framework (Use on Every Problem)

Before writing a single line of code, follow these 5 steps:

1. **Understand with Small Examples (Manual Dry Run)**
   - Take 2–3 tiny inputs (including edge cases: empty, 1 element, negatives, duplicates).
   - Solve it by hand *without thinking about code*. Notice what your brain naturally does.
2. **Brute Force First**
   - Ask: *"What is the simplest, dumbest way that works?"* (usually nested loops or trying all possibilities).
   - Write down its time complexity. Never skip this — brute force gives you the baseline.
3. **Find the Bottleneck (Repeated Work)**
   - Ask: *"What am I computing again and again?"*
   - Repeated lookup → **Hashing**
   - Repeated subarray sum → **Prefix Sum / Sliding Window**
   - Sorted / monotonic search → **Binary Search / Two Pointers**
   - Overlapping subproblems → **DP / Memoization**
4. **Pick the Pattern from Constraints**
   - `n ≤ 20` → Backtracking / Recursion / Bitmask ($O(2^n)$ or $O(n!)$)
   - `n ≤ 10^3` → $O(n^2)$ nested loops / 2D DP
   - `n ≤ 10^5` → $O(n \log n)$ Sorting / Binary Search / Heap, or $O(n)$ Two Pointers / Hashing / Stack
   - `n ≥ 10^8` → $O(\log n)$ or $O(1)$ Math / Binary Search
5. **Dry Run Before Running**
   - Trace variables (`i`, `j`, `low`, `high`, `ans`) on paper for 1 normal case and 1 edge case (`[]`, `[1]`, `n=0`).

---

## 2. Pattern-by-Pattern Logic Building Playbook

### 1) Pattern Loops (Nested Loops)
- **When to use:** Printing shapes, matrices, grids.
- **How to think:**
  - Outer loop = **number of rows** (`i`).
  - Inner loop = **columns in row `i`** (`j`) — find the formula connecting `j` to `i` and `n` (spaces, stars/chars, trailing spaces).
  - Check **symmetry**: split top half and bottom half into two simple loops.

---

### 2) Math & Number Theory
- **When to use:** Digits, divisibility, primes, GCD/LCM, modular arithmetic.
- **Core tricks:**
  - Extract last digit: `n % 10`, remove last digit: `n // 10`.
  - Digit count: `int(log10(n)) + 1`.
  - Divisors & Prime check: loop only up to `isqrt(n)` (factors come in pairs `i` and `n // i`).
  - GCD: **Euclid's Algorithm** → `gcd(a, b) = gcd(b, a % b)`.

---

### 3) Recursion
- **When to use:** Problem can be broken into **one smaller version of itself** (trees, strings, arrays, subsequences).
- **3 Golden Rules:**
  1. **Base Case:** When should it stop? (smallest valid/invalid input: `n == 0`, `len(s) == 0`, `i == len(arr)`).
  2. **Trust the Recursive Call:** Assume `solve(smaller_input)` already gives the right answer.
  3. **Combine / Self Work:** What one step do I do with `arr[0]` or `s[0]` + `smallAns`?
- **Head vs Tail:** Do work *before* the recursive call (top-down / accumulator) or *after* (bottom-up).

---

### 4) Arrays & Prefix Sum
- **When to use:** Subarray sums, range queries, frequency/running totals.
- **How to think:**
  - If you need `sum(L..R)` multiple times → build `prefix[i] = prefix[i-1] + arr[i]`.
  - `sum(L..R) = prefix[R] - prefix[L-1]`.
  - Pair with a **HashMap** (`{prefix_sum: count/index}`) for *"subarray with sum K"* problems.

---

### 5) Two Pointers
- **When to use:** Sorted arrays, pairs/triplets with target sum, palindromes, reversing, removing duplicates in-place.
- **Trigger words:** *"Sorted array"*, *"pair sum"*, *"in-place"*, *"palindrome"*.
- **2 Main Shapes:**
  - **Opposite ends (`left = 0, right = n - 1`):** Move `left += 1` if sum is too small, `right -= 1` if too big.
  - **Fast & Slow (`slow = 0, fast = 0`):** `fast` scans ahead, `slow` marks the write position (or cycle detection in Linked List).

---

### 6) Sliding Window
- **When to use:** Contiguous **subarray** or **substring** with max/min length, sum, or at most `K` distinct chars.
- **Trigger words:** *"Contiguous subarray"*, *"substring"*, *"longest/shortest window"*, *"size K"*.
- **How to think:**
  - **Fixed window (`k`):** Add `arr[right]`, remove `arr[right - k]`.
  - **Variable window:** Expand `right` to include elements; while condition breaks, shrink `left += 1` until valid again; update `ans`.

---

### 7) Binary Search (Sorted + Search on Answer)
- **When to use:** Sorted data OR finding the **minimum/maximum feasible value** (*"minimize the max"*, *"koko eating bananas"*, *"allocate books"*).
- **How to think:**
  - Classic: `mid = (low + high) // 2`; eliminate half the search space every step.
  - **BS on Answer:** Ask *"If `X` works, does every value > `X` (or < `X`) also work?"* If yes (monotonic `False, False, True, True`), binary search on the answer range `[min_ans, max_ans]`.

---

### 8) Hashing (HashMap / HashSet)
- **When to use:** Fast $O(1)$ lookup, frequency count, duplicates, anagrams, *"Two Sum"*.
- **How to think:**
  - Whenever your brute force has an inner loop searching *"does `target - x` exist?"* → store seen elements in a `dict` or `set`.

---

### 9) Sorting
- **When to use:** Intervals (merge, overlap), greedy ordering, bringing equal/close elements together.
- **How to think:**
  - Always ask: *"Does sorting the input first make the problem obvious?"* (e.g., anagrams, meeting rooms, kth element).
  - Know **Merge Sort** (divide & conquer, stable, $O(n \log n)$) and **Quick Sort** (partition around pivot).

---

### 10) Stacks & Monotonic Stack
- **When to use:** Matching brackets, undo/history, expression evaluation, **Next Greater / Next Smaller Element**.
- **Trigger words:** *"Next greater"*, *"previous smaller"*, *"valid parentheses"*, *"histogram"*.
- **How to think:**
  - Keep a stack that maintains increasing or decreasing order. Pop elements that are beaten by the current element — the element that pops them *is* their Next Greater/Smaller answer!

---

### 11) Queues & Deque
- **When to use:** First-in-first-out processing, level-order traversal (BFS), **Sliding Window Maximum** (monotonic deque).

---

### 12) Linked List
- **When to use:** Pointer manipulation without extra array space.
- **Core patterns:**
  - **Dummy node** at head to avoid edge cases on head deletion/insertion.
  - **Fast & Slow pointers** (`fast` moves 2 steps, `slow` moves 1) → middle of list, cycle detection.
  - **In-place reversal:** Track `prev`, `curr`, `nxt = curr.next`.

---

### 13) Trees (DFS & BFS)
- **When to use:** Hierarchical data, BSTs, paths, depth/height, ancestor queries.
- **How to think:**
  - **DFS (Recursion):** Ask *"What do I need from `left` subtree and `right` subtree to compute the answer at `node`?"* (Postorder is king for height, diameter, balanced check).
  - **BFS (Queue):** Level-by-level processing (`for _ in range(len(q))`).

---

### 14) Graphs (BFS, DFS, Topological Sort, Shortest Path)
- **When to use:** Networks, grids/islands, dependencies, connected components.
- **How to think:**
  - **Unweighted shortest path / minimum steps** → **BFS**.
  - **Explore all paths / cycle / connected components** → **DFS**.
  - **Task order / prerequisites (DAG)** → **Topological Sort (Kahn's BFS with indegree)**.
  - **Weighted shortest path** → **Dijkstra (Min-Heap)**.

---

### 15) Backtracking
- **When to use:** Generate **all** combinations, subsets, permutations, N-Queens, Sudoku, word search.
- **3-Step Template:**
  1. **Choose** (add element / mark visited)
  2. **Explore** (recurse to next index/state)
  3. **Un-choose** (pop / unmark visited so next branch starts clean)

---

### 16) Greedy
- **When to use:** Local best choice leads to global best (intervals, scheduling, coin change with canonical coins, jump game).
- **How to think:**
  - Sort by end time / ratio / value, then pick greedily. Always test against a counter-example — if greedy fails on a small case, you probably need **DP**.

---

### 17) Dynamic Programming (DP)
- **When to use:** *"Count total ways"*, *"minimum/maximum cost"*, *"can we reach..."* AND overlapping subproblems exist.
- **4-Step DP Recipe:**
  1. **Define State:** What does `dp[i]` (or `dp[i][j]`) represent?
  2. **Transition:** How does `dp[i]` come from smaller states (`dp[i-1]`, `dp[i-2]`, take/not-take)?
  3. **Base Case:** Smallest known values (`dp[0]`).
  4. **Memoize → Tabulate → Space Optimize.**

---

## 3. Quick Cheat Sheet: Problem Clue → Pattern

| If the problem says... | Think of... |
|---|---|
| Sorted array / find target / min-max feasible | **Binary Search** |
| Pairs / triplets in sorted array / palindrome | **Two Pointers** |
| Longest / shortest contiguous subarray or substring | **Sliding Window** |
| Fast lookup / frequency / duplicates / subarray sum = K | **Hashing + Prefix Sum** |
| Next greater / smaller element / brackets | **Monotonic Stack** |
| All subsets / permutations / combinations | **Backtracking** |
| Minimum steps / level order / unweighted shortest path | **BFS** |
| Connected components / grid islands / all paths | **DFS** |
| Optimal choice with sorting / intervals | **Greedy** |
| Max/min/count ways with choices & overlapping subproblems | **Dynamic Programming** |
