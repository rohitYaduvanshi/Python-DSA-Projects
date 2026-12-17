# 01-Basics — Practice Solutions

> Pehle khud try karo, uske baad hi yahan logic aur dry run match karo!

---

## Lesson 01: Conditions & Guard Clauses

### 1. FizzBuzz
```python
def fizz_buzz(n):
    # Sabse strict condition (dono se divisible) sabse upar
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    return str(n)
```

### 2. Password Validator
```python
def is_valid_password(pwd):
    if len(pwd) < 8:
        return False
    if " " in pwd:
        return False
    has_digit = False
    for ch in pwd:
        if ch.isdigit():
            has_digit = True
            break
    return has_digit
```

### 3. Triangle Type Validator
```python
def triangle_type(a, b, c):
    # Guard clause: triangle inequality
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        return "Invalid Triangle"
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    return "Scalene"
```

---

## Lesson 02: Loops, Counting & Accumulation

### 1. Count Vowels
```python
def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"
    for ch in s:
        if ch in vowels:
            count += 1
    return count
```

### 2. Factorial & Odd Sum
```python
def fact_and_odd_sum(n):
    fact = 1
    odd_sum = 0
    for i in range(1, n + 1):
        fact *= i
        if i % 2 == 1:
            odd_sum += i
    return fact, odd_sum
```

### 3. Count Elements Greater Than Previous
```python
def count_greater_than_prev(nums):
    if len(nums) <= 1:
        return 0
    count = 0
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            count += 1
    return count
```

---

## Lesson 03: Digit Extraction & Reversal

### 1. Product of Digits
```python
def product_of_digits(n):
    if n == 0:
        return 0
    prod = 1
    while n > 0:
        prod *= n % 10
        n //= 10
    return prod
```

### 2. Count Even & Odd Digits
```python
def count_even_odd_digits(n):
    if n == 0:
        return 1, 0  # 0 ek even digit hai
    even_cnt = 0
    odd_cnt = 0
    n = abs(n)
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            even_cnt += 1
        else:
            odd_cnt += 1
        n //= 10
    return even_cnt, odd_cnt
```

### 3. Digital Root (Add Digits Until Single Digit)
```python
def add_digits_single(n):
    while n >= 10:
        total = 0
        while n > 0:
            total += n % 10
            n //= 10
        n = total
    return n
```
