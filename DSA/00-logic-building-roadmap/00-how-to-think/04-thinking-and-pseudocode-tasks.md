# 04 — Hands-On Tasks: Thinking Style & Pseudocode Workbook

Code likhne se pehle **sochna** aur **pseudocode likhna** — yahi real skill hai.  
Neeche **8 tasks** hain (Easy → Backend). Har task mein **Python code mat likho!** Pehle **Thinking Box** aur **Pseudocode** khud bharo, phir [task-solutions.md](./task-solutions.md) se match karo.

---

## 📝 Har Task Ke Liye Ye Template Use Karo

```text
1. Input & Output:
2. Edge Case (empty / 0 / negative):
3. Variables & Initialization (loop ke BAHAR):
4. Mind Conversation ("First I ask..., then I notice..., so I decide..."):
5. Pseudocode:
   FUNCTION ...
6. Paper Dry Run (1 small input):
```

---

## Task 1 (Basics): Count Passing Students
**Problem:** Ek list `marks` di gayi hai (e.g., `[25, 40, 82, 19, 55]`). Passing marks `>= 40` hain. Kitne students pass hue, count return karo.
- **Your Thinking Prompt:**
  - *First I ask:* Mujhe kya return karna hai — pass hone walon ki list ya sirf unka count?
  - *Initialization:* `count` loop ke andar hoga ya bahar? Initial value kya hogi?
  - *One step:* Ek student ke `mark` ke saath kya check karoon?
- **Write Your Pseudocode Here (on paper or copy below):**
```text
FUNCTION count_passed(marks):
    // Step 1: initialize
    // Step 2: loop & check
    // Step 3: return
```

---

## Task 2 (Digits): Count How Many Times Digit `k` Appears
**Problem:** Ek positive number `n` aur ek digit `k` diya hai (e.g., `n = 12232, k = 2` → output `3`). Bina string convert kiye count nikalo.
- **Your Thinking Prompt:**
  - *First I ask:* Number ka last digit kaise milta hai? (`% 10`) Aur hatate kaise hain? (`// 10`)
  - *Edge case:* Agar `n = 0` aur `k = 0` ho toh kya hoga?
  - *Stop condition:* `while` loop kab rukega?
- **Write Your Pseudocode:**
```text
FUNCTION count_digit_k(n, k):
    // Handle n == 0 edge case first
    // Loop while n > 0
```

---

## Task 3 (Pattern): Right-Aligned Star Triangle
**Problem:** `n = 4` ke liye print karo:
```text
   *
  **
 ***
****
```
- **Your Thinking Prompt:**
  - *First I ask:* Total kitni rows hain? Har row mein pehle kya print ho raha hai (spaces) aur phir kya (stars)?
  - *Row table banao:* `i = 1..4` ke liye spaces aur stars ki count likho!
- **Write Your Pseudocode:**
```text
FUNCTION right_triangle(n):
    FOR i FROM 1 TO n:
        // spaces count = ?
        // stars count = ?
```

---

## Task 4 (Arrays): Find First & Last Index of Target
**Problem:** Ek list `nums = [5, 2, 7, 2, 9]` aur `target = 2` diya hai. Pehla aur aakhri index `[1, 3]` return karo (na mile toh `[-1, -1]`).
- **Your Thinking Prompt:**
  - *First I ask:* Kya `first` aur `last` ko `-1` se initialize karna sahi hai?
  - *Then I notice:* Jab `nums[i] == target` pehli baar mile tab `first` set hoga (`if first == -1:`), lekin `last` har baar update hoga!
- **Write Your Pseudocode:**
```text
FUNCTION first_and_last(nums, target):
    // init first = -1, last = -1
    // loop with index i
```

---

## Task 5 (Two Pointers): Pair Sum in Sorted Array
**Problem:** Sorted list `nums = [1, 3, 4, 6, 8, 11]` aur `target = 10` diya hai. Check karo ki koi 2 numbers ka sum `10` hai (`True/False`).
- **Your Thinking Prompt:**
  - *First I ask:* Array **sorted** hai — iska fayda kaise uthaun?
  - *So I decide:* `left = 0`, `right = len - 1`. Agar `nums[left] + nums[right] < target` ho toh kis pointer ko move karna chahiye? Aur `> target` ho toh?
- **Write Your Pseudocode:**
```text
FUNCTION has_pair_sum(nums, target):
    // left = 0, right = length(nums) - 1
    // while left < right: ...
```

---

## Task 6 (HashMap): Most Frequent Word in Logs
**Problem:** API endpoint hits ki list di hai: `["/login", "/home", "/login", "/cart", "/login", "/home"]`. Sabse zyada hit hone wala endpoint return karo.
- **Your Thinking Prompt:**
  - *First I ask:* Har endpoint ka count store karne ke liye kaunsa structure best hai? (`dict`)
  - *Then I notice:* Ek pass mein count bhar sakte hain aur saath hi `best_endpoint` aur `best_count` track kar sakte hain!
- **Write Your Pseudocode:**
```text
FUNCTION top_endpoint(logs):
    // Guard clause if logs empty
    // freq = empty map, best_ep = "", best_cnt = 0
```

---

## Task 7 (Recursion): Sum of Array Elements
**Problem:** Recursion use karke array `arr = [2, 4, 6, 8]` ka sum nikalo (`20`).
- **Your Thinking Prompt:**
  - *Base case:* Agar `idx == len(arr)` (ya empty array) toh sum kya hoga? (`0`)
  - *Leap of faith:* Maan lo `sum_arr(arr, idx + 1)` baaki elements ka sum laakar dega.
  - *Self work:* Usme kya add karoon? (`arr[idx]`)
- **Write Your Pseudocode:**
```text
FUNCTION sum_arr(arr, idx):
    // Base case
    // Recursive call + self work
```

---

## Task 8 (Backend Flow): Coupon & Stock Validator API
**Problem:** Request `{"item": "mouse", "qty": 2, "coupon": "OFF20"}`, `stock = {"mouse": 5}`, `prices = {"mouse": 500}` diya hai. Validate karo (`qty > 0`, item in stock, `qty <= stock[item]`), total nikalo, `"OFF20"` pe 20% off lagao, aur status code (`200` / `400` / `404` / `409`) ke saath response return karo.
- **Your Thinking Prompt:**
  - *Pipeline:* `Request -> Validate -> Process -> Response`.
  - *Guard clauses order:* Pehle missing/bad `qty` (`400`), phir item missing (`404`), phir insufficient stock (`409`), phir discount calculation (`200`).
- **Write Your Pseudocode:**
```text
FUNCTION checkout_api(payload, stock, prices):
    // 1. Parse & sanitize
    // 2. Guard clauses (400, 404, 409)
    // 3. Deduct stock & apply coupon
    // 4. Return 200 response
```

---

> **Rule:** Jab tak tum khud in 8 tasks ka **Thinking Box + Pseudocode** nahi likhte, tab tak [task-solutions.md](./task-solutions.md) mat kholna!
