# 01 — Nested Loops: Rows vs Columns Pattern

> **Pattern First:** Har pattern question mein sirf 2 cheezein dekho:  
> 1. **Outer loop (`i`)** = kitni **rows** (lines) print karni hain.  
> 2. **Inner loop (`j`)** = row `i` mein kitne **columns** print karne hain aur kya print karna hai (`*`, `i`, ya `j`).

---

## 1. Problem Statement
Ek integer `n` diya hai (e.g., `n = 4`). Neeche diya gaya right-angled number triangle print karo:
```text
1
12
123
1234
```

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Total kitni lines print ho rahi hain? `n = 4` ke liye 4 lines! Toh outer loop `i = 1` se `n` tak chalega.
- *Then I notice:* Har row mein kitne numbers hain?
  - Row `1` → `1` number (`1`)
  - Row `2` → `2` numbers (`12`)
  - Row `3` → `3` numbers (`123`)
  - Row `4` → `4` numbers (`1234`)
- *So I decide:* Row `i` mein inner loop `j` ko `1` se `i` tak chalana hai, aur `j` print karna hai (`end=""` ke saath taaki same line mein rahe).
- *Finally:* Jab row `i` ka inner loop khatam ho, toh ek `print()` lagana hai taaki agli row nayi line pe aaye.

---

## 3. Plain-English Steps
1. Outer loop `i` ko `1` se `n` tak chalao (har row ke liye).
2. Har row ke andar, inner loop `j` ko `1` se `i` tak chalao.
3. Inner loop mein `j` print karo bina newline ke (`end=""`).
4. Inner loop khatam hote hi ek newline print karo (`print()`).

---

## 4. Pseudocode
```text
FUNCTION number_triangle(n):
    FOR i FROM 1 TO n:
        FOR j FROM 1 TO i:
            PRINT j WITHOUT NEWLINE
        PRINT NEWLINE
```

---

## 5. Dry Run Table
Input: `n = 3`

| Outer `i` | Inner `j` values | Printed in row | Output so far |
|---|---|---|---|
| `1` | `1` | `1` | `1` |
| `2` | `1, 2` | `12` | `1\n12` |
| `3` | `1, 2, 3` | `123` | `1\n12\n123` |

---

## 6. Final Code (Python)
```python
def number_triangle(n):
    # Outer loop: total rows (1 se n tak)
    for i in range(1, n + 1):
        # Inner loop: row i mein 1 se i tak columns
        for j in range(1, i + 1):
            print(j, end="")  # Same line mein print karo
        print()               # Row complete -> next line pe jao


number_triangle(4)
```

---

## 7. Common Mistakes Beginners Make
1. **`print()` ko inner loop ke andar likh dena:** Har number nayi line pe chala jayega.
2. **`range(1, i)` likhna `range(1, i + 1)` ki jagah:** Python mein `range` ka end exclusive hota hai, isliye `i` miss ho jayega.
3. **`i` aur `j` confuse karna:** `1, 12, 123` mein `j` print hota hai; `1, 22, 333` mein `i` print hota hai.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Row-Column Mapping (`i` = rows, `j` = columns from `1..i` or `1..n-i+1`)**
- **3 Similar Problems:**
  1. Same-row number triangle (`1`, `22`, `333`, `4444` — print `i`).
  2. Inverted star triangle (`****`, `***`, `**`, `*` — `range(n - i + 1)`).
  3. Alphabet triangle (`A`, `AB`, `ABC` — `chr(64 + j)`).

---

## 9. Backend Connection
Nested loops real backend mein **2D tables / matrix data** process karne mein aate hain:
- Har order ke andar uske items iterate karna (`for order in orders: for item in order.items:`).
- CSV / Excel report generation: outer loop = rows (users), inner loop = columns (fields).

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** `n = 4` ke liye inverted number triangle print karo: `1234`, `123`, `12`, `1`.
2. **Easy-Medium:** Floyd's Triangle print karo (`n = 4` → `1`, `2 3`, `4 5 6`, `7 8 9 10`).
3. **Medium:** `n = 4` ke liye alternating binary triangle print karo (`1`, `01`, `101`, `0101`).

*(Solutions: [solutions.md](./solutions.md))*
