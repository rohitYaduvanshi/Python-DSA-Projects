# 04 — Thinking & Pseudocode Tasks: Solutions

Apna likha hua **Mind Conversation** aur **Pseudocode** yahan se compare karo. Exact same words zaroori nahi — **logic aur steps** match hone chahiye!

---

## Task 1: Count Passing Students
- **Thinking:** Input list `marks`, Output integer `count`. Loop ke bahar `count = 0`. Har `m` ke liye check `m >= 40` → `count += 1`.
```text
FUNCTION count_passed(marks):
    count = 0
    FOR EACH m IN marks:
        IF m >= 40:
            count = count + 1
    RETURN count
```

---

## Task 2: Count Digit `k` in `n`
- **Thinking:** Agar `n == 0`: agar `k == 0` toh `1`, warna `0`. Warna `count = 0`, jab tak `n > 0`, `digit = n % 10`, agar `digit == k` toh `count += 1`, aur `n = n // 10`.
```text
FUNCTION count_digit_k(n, k):
    IF n == 0:
        RETURN 1 IF k == 0 ELSE 0

    count = 0
    WHILE n > 0:
        digit = n % 10
        IF digit == k:
            count = count + 1
        n = n // 10
    RETURN count
```

---

## Task 3: Right-Aligned Star Triangle
- **Thinking:** `i` from `1` to `n`. Row `i` mein `n - i` spaces aur `i` stars.
```text
FUNCTION right_triangle(n):
    FOR i FROM 1 TO n:
        PRINT " " repeated (n - i) times WITHOUT NEWLINE
        PRINT "*" repeated i times WITHOUT NEWLINE
        PRINT NEWLINE
```

---

## Task 4: First & Last Index of Target
- **Thinking:** `first = -1`, `last = -1`. Loop `i` from `0` to `len(nums) - 1`. Jab `nums[i] == target`: agar `first == -1` hai toh `first = i` set karo; aur `last = i` hamesha update karo.
```text
FUNCTION first_and_last(nums, target):
    first = -1
    last = -1
    FOR i FROM 0 TO length(nums) - 1:
        IF nums[i] == target:
            IF first == -1:
                first = i
            last = i
    RETURN [first, last]
```

---

## Task 5: Pair Sum in Sorted Array
- **Thinking:** Sorted hai toh `left = 0`, `right = n - 1`. Sum chhota hai toh bada number chahiye (`left += 1`), sum bada hai toh chhota number chahiye (`right -= 1`).
```text
FUNCTION has_pair_sum(nums, target):
    left = 0
    right = length(nums) - 1
    WHILE left < right:
        curr = nums[left] + nums[right]
        IF curr == target:
            RETURN TRUE
        ELSE IF curr < target:
            left = left + 1
        ELSE:
            right = right - 1
    RETURN FALSE
```

---

## Task 6: Most Frequent Endpoint in Logs
- **Thinking:** Empty check pehle. `freq = {}` mein har endpoint count karo, aur jab `freq[ep] > best_cnt` ho toh `best_cnt` aur `best_ep` update karo.
```text
FUNCTION top_endpoint(logs):
    IF length(logs) == 0:
        RETURN None
    freq = empty map
    best_ep = ""
    best_cnt = 0
    FOR EACH ep IN logs:
        freq[ep] = freq.get(ep, 0) + 1
        IF freq[ep] > best_cnt:
            best_cnt = freq[ep]
            best_ep = ep
    RETURN best_ep
```

---

## Task 7: Sum of Array Elements (Recursion)
- **Thinking:** Base case `idx == length(arr)` → return `0`. Leap of faith: `sum_arr(arr, idx + 1)` bacha hua sum dega. Self work: `arr[idx] + small_ans`.
```text
FUNCTION sum_arr(arr, idx):
    IF idx == length(arr):
        RETURN 0
    small_ans = sum_arr(arr, idx + 1)
    RETURN arr[idx] + small_ans
```

---

## Task 8: Checkout API Flow
- **Thinking:** `Request -> Validate (400, 404, 409) -> Process (deduct stock, calculate discount) -> Response (200)`.
```text
FUNCTION checkout_api(payload, stock, prices):
    item = lower(trim(payload.get("item", "")))
    qty = payload.get("qty", 0)
    coupon = payload.get("coupon", "")

    IF item == "" OR qty <= 0:
        RETURN {"status": 400, "error": "Invalid item or qty"}
    IF item NOT IN stock:
        RETURN {"status": 404, "error": "Item not found"}
    IF stock[item] < qty:
        RETURN {"status": 409, "error": "Insufficient stock"}

    stock[item] = stock[item] - qty
    total = prices[item] * qty
    IF coupon == "OFF20":
        total = total * 0.80

    RETURN {"status": 200, "data": {"item": item, "qty": qty, "total": total}}
```
