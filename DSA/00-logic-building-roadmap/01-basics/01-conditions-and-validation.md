# 01 — Conditions & Guard Clauses (Decision Making Pattern)

> **Pattern First:** Har condition problem mein **sabse pehle invalid / edge cases ko bahar nikalo** (Guard Clause), phir main rules check karo (sabse strict rule upar, general neeche).

---

## 1. Problem Statement
Ek user ki age aur membership status diya gaya hai (`age: int`, `is_member: bool`). Tumhein ticket price decide karna hai:
- Agar `age < 0` ya `age > 120` → `"Invalid Age"` return karo.
- Agar `age < 12` → price `100`
- Agar `age >= 60` → price `120`
- Baaki sab ke liye `200`, lekin agar `is_member` True hai toh `50` discount milega.

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Mujhe kya mil raha hai? Ek integer `age` aur ek boolean `is_member`. Output kya hoga? Ya toh `"Invalid Age"` string ya final ticket price integer.
- *Then I notice:* Galat age (`-5` ya `150`) pe discount apply nahi hona chahiye! Agar main discount baad mein lagane ki sochu, toh pehle hi galat input ko rokna padega.
- *So I decide:* Sabse pehle **Guard Clause** lagaunga (`if age < 0 or age > 120: return "Invalid Age"`). Iske baad `if / elif / else` se base price nikalunga.
- *Finally I notice:* Discount sirf valid ages pe lagna hai, aur `is_member` har valid age category pe lag sakta hai — isliye discount check ko `if / elif / else` ke *baad* ek alag `if` mein likhna clean rahega.

---

## 3. Plain-English Steps
1. Check karo ki `age` valid range (`0` se `120`) ke bahar toh nahi; agar hai toh turant `"Invalid Age"` return karo.
2. Age ke hisaab se `price` set karo (`< 12` → `100`, `>= 60` → `120`, warna `200`).
3. Agar `is_member` True hai, toh `price` mein se `50` minus karo.
4. `price` return karo.

---

## 4. Pseudocode
```text
FUNCTION calculate_ticket(age, is_member):
    IF age < 0 OR age > 120:
        RETURN "Invalid Age"

    IF age < 12:
        price = 100
    ELSE IF age >= 60:
        price = 120
    ELSE:
        price = 200

    IF is_member == TRUE:
        price = price - 50

    RETURN price
```

---

## 5. Dry Run Table
Input: `age = 65, is_member = True`

| Step | Check | Result | `price` |
|---|---|---|---|
| 1 | `65 < 0 or 65 > 120` | False (valid) | — |
| 2 | `65 < 12` | False | — |
| 3 | `65 >= 60` | True | `120` |
| 4 | `is_member == True` | True | `120 - 50 = 70` |
| 5 | Return | `70` | `70` |

Edge Input: `age = -3, is_member = True` → Step 1 True → immediately returns `"Invalid Age"`.

---

## 6. Final Code (Python)
```python
def calculate_ticket(age, is_member):
    # Guard clause: invalid input ko sabse pehle return kar do
    if age < 0 or age > 120:
        return "Invalid Age"

    # Age brackets check karo (mutually exclusive -> if/elif/else)
    if age < 12:
        price = 100
    elif age >= 60:
        price = 120
    else:
        price = 200

    # Independent rule: membership discount har valid age pe lag sakta hai
    if is_member:
        price -= 50

    return price


print(calculate_ticket(65, True))   # 70
print(calculate_ticket(-3, True))   # Invalid Age
```

---

## 7. Common Mistakes Beginners Make
1. **Guard clause last mein likhna:** Pehle discount/calculation kar dena aur baad mein `age < 0` check karna.
2. **`if` ke badle `elif` bhool jana:** Agar `if age < 12` ke baad `if age >= 60` ki jagah `if age < 60` likh diya, toh `age = 10` dono mein ghus jayega! Mutually exclusive rules mein hamesha `elif` use karo.
3. **Rule order ulta rakhna:** Jaise grade system mein `score >= 60` upar aur `score >= 90` neeche rakh dena (`95` bhi `>= 60` mein pakda jayega!). Hamesha strict/badi condition upar rakho.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Guard Clause + Ordered Branching** (Invalid cases pehle return karo, phir strict-to-general conditions, phir independent modifiers).
- **3 Similar Problems:**
  1. Leap year checker (`% 400`, `% 100`, `% 4` — strictness order matter karta hai).
  2. Electricity bill calculator (slab-wise pricing).
  3. Triangle type validator (`a + b > c` guard clause, phir equilateral / isosceles / scalene).

---

## 9. Backend Connection
Real backend APIs mein har endpoint ke top pe **Guard Clauses** hote hain:
- Check `if not user:` → `404 Not Found`
- Check `if not user.is_active:` → `403 Forbidden`
- Check `if amount <= 0:` → `400 Bad Request`
Isse deep nested `if-else` (arrow code) nahi banta aur code clean rehta hai.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek number `n` diya hai. Check karo ki woh `3` aur `5` dono se divisible hai (`"FizzBuzz"`), sirf `3` se (`"Fizz"`), sirf `5` se (`"Buzz"`), ya kisi se nahi (number khud).
2. **Easy-Medium:** Ek password string `pwd` valid hai ya nahi check karo: length `>= 8` honi chahiye, kam se kam 1 digit ho, aur space (`" "`) nahi honi chahiye.
3. **Medium:** Teen numbers `a, b, c` diye hain. Pehle check karo ki valid triangle bana sakte hain ya nahi, phir batao ki `Equilateral`, `Isosceles`, ya `Scalene` hai.

*(Solutions: [solutions.md](./solutions.md))*
