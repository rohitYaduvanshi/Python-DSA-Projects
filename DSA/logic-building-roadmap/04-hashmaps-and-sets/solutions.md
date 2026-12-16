# 04-HashMaps-and-Sets — Practice Solutions

---

## Lesson 01: Set for Fast Lookup

### 1. Intersection of Two Arrays
```python
def intersection(nums1, nums2):
    set1 = set(nums1)
    res = set()
    for x in nums2:
        if x in set1:
            res.add(x)
    return list(res)
```

### 2. Missing Number
```python
def missing_number(nums):
    num_set = set(nums)
    for i in range(len(nums) + 1):
        if i not in num_set:
            return i
```

### 3. Longest Consecutive Sequence
```python
def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for x in num_set:
        # Sirf sequence ke start element se count shuru karo
        if x - 1 not in num_set:
            curr = x
            length = 1
            while curr + 1 in num_set:
                curr += 1
                length += 1
            best = max(best, length)
    return best
```

---

## Lesson 02: HashMap Complement & Grouping

### 1. Check If N and Its Double Exist
```python
def check_if_exist(arr):
    seen = set()
    for x in arr:
        if (2 * x in seen) or (x % 2 == 0 and x // 2 in seen):
            return True
        seen.add(x)
    return False
```

### 2. Group Anagrams
```python
def group_anagrams(strs):
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())
```

### 3. Subarray Sum Equals K
```python
def subarray_sum(nums, k):
    prefix_counts = {0: 1}  # Empty prefix sum 0 ek baar aaya hai
    curr_sum = 0
    ans = 0
    for x in nums:
        curr_sum += x
        need = curr_sum - k
        if need in prefix_counts:
            ans += prefix_counts[need]
        prefix_counts[curr_sum] = prefix_counts.get(curr_sum, 0) + 1
    return ans
```
