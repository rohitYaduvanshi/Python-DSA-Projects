# 05-Recursion — Practice Solutions

---

## Lesson 01: Base Case & Trusting the Subproblem

### 1. Print 1 to N and N to 1
```python
def print_1_to_n(n):
    if n == 0:
        return
    print_1_to_n(n - 1)  # Pehle chhote print karo (Head recursion)
    print(n)

def print_n_to_1(n):
    if n == 0:
        return
    print(n)             # Pehle n print karo (Tail recursion)
    print_n_to_1(n - 1)
```

### 2. Sum of Digits
```python
def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)
```

### 3. Fast Power O(log n)
```python
def fast_power(x, n):
    if n == 0:
        return 1
    half = fast_power(x, n // 2)
    if n % 2 == 0:
        return half * half
    return x * half * half
```

---

## Lesson 02: Recursion on Arrays & Strings

### 1. Check Sorted Array
```python
def is_sorted(arr, idx=0):
    if idx >= len(arr) - 1:
        return True
    if arr[idx] > arr[idx + 1]:
        return False
    return is_sorted(arr, idx + 1)
```

### 2. Remove Character 'a'
```python
def remove_char(s, target='a', idx=0):
    if idx == len(s):
        return ""
    rest = remove_char(s, target, idx + 1)
    if s[idx] == target:
        return rest
    return s[idx] + rest
```

### 3. Palindrome String (Index-Based)
```python
def is_palindrome(s, left=0, right=None):
    if right is None:
        right = len(s) - 1
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return is_palindrome(s, left + 1, right - 1)
```
