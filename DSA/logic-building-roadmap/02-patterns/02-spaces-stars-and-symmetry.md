# 02 — Spaces, Stars & Symmetry Pattern

> **Pattern First:** Jab bhi pyramid ya diamond dikhe, har row ko 3 hisson mein todo:  
> **[Leading Spaces] + [Stars / Characters] + [Newline]**  
> Aur agar shape upar-neeche symmetric hai (diamond), toh use **2 alag parts (top half + bottom half)** mein tod do.

---

## 1. Problem Statement
Ek integer `n` diya hai (e.g., `n = 4`). Centered star pyramid print karo:
```text
   *
  ***
 *****
*******
```

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Kitni rows hain? `n = 4` rows (`i = 0, 1, 2, 3`).
- *Then I notice:* Har row mein pehle **spaces** hain, phir **stars** hain! Chalo table banakar formula nikalte hain:
  - `i = 0`: `3` spaces, `1` star
  - `i = 1`: `2` spaces, `3` stars
  - `i = 2`: `1` space, `5` stars
  - `i = 3`: `0` spaces, `7` stars
- *So I see the formula:*
  - Spaces = `n - i - 1`
  - Stars = `2 * i + 1`
- *Finally:* Har row mein pehle `n - i - 1` spaces print karo, phir `2 * i + 1` stars print karo, phir newline!

---

## 3. Plain-English Steps
1. Outer loop `i` ko `0` se `n - 1` tak chalao.
2. Pehle inner loop mein `n - i - 1` spaces (`" "`) print karo (`end=""`).
3. Doosre inner loop mein `2 * i + 1` stars (`"*"`) print karo (`end=""`).
4. Row ke end mein `print()` se newline do.

---

## 4. Pseudocode
```text
FUNCTION star_pyramid(n):
    FOR i FROM 0 TO n - 1:
        PRINT " " repeated (n - i - 1) times WITHOUT NEWLINE
        PRINT "*" repeated (2 * i + 1) times WITHOUT NEWLINE
        PRINT NEWLINE
```

---

## 5. Dry Run Table
Input: `n = 4`

| `i` | Spaces (`n - i - 1`) | Stars (`2 * i + 1`) | Row Output |
|---|---|---|---|
| `0` | `3` | `1` | `"   *"` |
| `1` | `2` | `3` | `"  ***"` |
| `2` | `1` | `5` | `" *****"` |
| `3` | `0` | `7` | `"*******"` |

---

## 6. Final Code (Python)
```python
def star_pyramid(n):
    for i in range(n):
        # Step 1: Left side ke spaces print karo
        for _ in range(n - i - 1):
            print(" ", end="")

        # Step 2: Odd count stars (1, 3, 5, 7...) print karo
        for _ in range(2 * i + 1):
            print("*", end="")

        # Step 3: Next row pe jao
        print()


star_pyramid(4)
```

---

## 7. Common Mistakes Beginners Make
1. **Formula ratna bina table banaye:** `n - i` vs `n - i - 1` mein confusion hota hai jab `i` `0` se start ho vs `1` se. Hamesha `i = 0, 1, 2` likh ke formula verify karo.
2. **Stars aur spaces ek hi loop mein mix kar dena:** Dono ko alag sequential inner loops mein rakho.
3. **Diamond ko ek hi loop mein likhne ki koshish:** Pehle seedha pyramid, phir ulta pyramid — code 2x simple ho jata hai!

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Row-Formula Table (`spaces(i)` + `symbols(i)`) & Symmetry Split**
- **3 Similar Problems:**
  1. Inverted star pyramid (`spaces = i`, `stars = 2*(n - i) - 1`).
  2. Full diamond (top pyramid + bottom inverted pyramid).
  3. Palindrome alphabet pyramid (`A`, `ABA`, `ABCBA`).

---

## 9. Backend Connection
CLI tools, terminal dashboards, aur formatted email/PDF invoices generate karte waqt alignment aur padding (`spaces` + `content` calculation) bilkul isi row-width math se hoti hai.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** `n = 4` ke liye right-aligned star triangle print karo (`   *`, `  **`, ` ***`, `****`).
2. **Easy-Medium:** `n = 4` ke liye **hollow square** print karo (sirf border pe `*`, andar `" "`).
3. **Medium:** `n = 4` ke liye **full diamond** print karo (`star_pyramid` + inverted pyramid).

*(Solutions: [solutions.md](./solutions.md))*
