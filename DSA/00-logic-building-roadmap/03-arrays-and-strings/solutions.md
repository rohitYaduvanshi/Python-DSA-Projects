# 03-Arrays-and-Strings — Practice Solutions

---

## Lesson 01: Traversal & Running Best

### 1. Is Array Sorted
```python
def is_sorted(nums):
    for i in range(1, len(nums)):
        if nums[i] < nums[i - 1]:
            return False
    return True
```

### 2. Best Time to Buy & Sell Stock
```python
def max_profit(prices):
    if not prices:
        return 0
    min_price = prices[0]
    best_profit = 0
    for price in prices:
        if price < min_price:
            min_price = price
        else:
            best_profit = max(best_profit, price - min_price)
    return best_profit
```

### 3. Max Consecutive Ones
```python
def find_max_consecutive_ones(nums):
    curr = 0
    best = 0
    for x in nums:
        if x == 1:
            curr += 1
            best = max(best, curr)
        else:
            curr = 0
    return best
```

---

## Lesson 02: Two Pointers & Reverse

### 1. In-Place Reverse
```python
def reverse_array(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr
```

### 2. Two Sum II (Sorted Array)
```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return []
```

### 3. Move Zeroes to End
```python
def move_zeroes(nums):
    slow = 0  # Next non-zero likhne ki position
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
    return nums
```

---

## Lesson 03: Frequency Counting & Sorting Basics

### 1. First Unique Character
```python
def first_uniq_char(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1
```

### 2. Selection Sort
```python
def selection_sort(nums):
    n = len(nums)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_idx]:
                min_idx = j
        nums[i], nums[min_idx] = nums[min_idx], nums[i]
    return nums
```

### 3. Most Frequent Element
```python
def most_frequent(nums):
    freq = {}
    best_num = nums[0]
    best_cnt = 0
    for x in nums:
        freq[x] = freq.get(x, 0) + 1
        if freq[x] > best_cnt:
            best_cnt = freq[x]
            best_num = x
    return best_num
```
