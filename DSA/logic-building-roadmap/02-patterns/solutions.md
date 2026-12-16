# 02-Patterns — Practice Solutions

---

## Lesson 01: Nested Loops (Rows vs Columns)

### 1. Inverted Number Triangle
```python
def inverted_number_triangle(n):
    for i in range(n):
        for j in range(1, n - i + 1):
            print(j, end="")
        print()
```

### 2. Floyd's Triangle
```python
def floyds_triangle(n):
    num = 1
    for i in range(1, n + 1):
        for _ in range(i):
            print(num, end=" ")
            num += 1
        print()
```

### 3. Alternating Binary Triangle
```python
def alternating_binary_triangle(n):
    for i in range(1, n + 1):
        val = 1 if i % 2 == 1 else 0
        for _ in range(i):
            print(val, end="")
            val = 1 - val
        print()
```

---

## Lesson 02: Spaces, Stars & Symmetry

### 1. Right-Aligned Star Triangle
```python
def right_aligned_triangle(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)
```

### 2. Hollow Square
```python
def hollow_square(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or i == n - 1 or j == n - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()
```

### 3. Full Diamond
```python
def full_diamond(n):
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))
    for i in range(1, n):
        print(" " * i + "*" * (2 * (n - i) - 1))
```
