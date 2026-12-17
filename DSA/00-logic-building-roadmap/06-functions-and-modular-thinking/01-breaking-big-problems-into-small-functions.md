# 01 — Modular Thinking: Breaking Big Problems Into Small Functions

> **Pattern First:** Jab bhi problem bada lage (jaise 4–5 rules ek saath), **ek hi 60-line function mat likho**!  
> Har sub-task ko ek **single-responsibility helper function** banao (`is_valid_email`, `calculate_discount`, `format_summary`), aur main function ko sirf ek **story ki tarah** unhe call karne do.

---

## 1. Problem Statement
Ek e-commerce order dictionary di gayi hai:
`order = {"items": [{"name": "Book", "price": 200, "qty": 2}, {"name": "Pen", "price": 20, "qty": 5}], "coupon": "SAVE10"}`
Tumhein final bill calculate karna hai:
1. Agar `items` empty ho ya kisi item ki `price <= 0` / `qty <= 0` ho → `{"error": "Invalid order"}` return karo.
2. Subtotal nikalo (`sum(price * qty)`).
3. Coupon apply karo: `"SAVE10"` pe 10% off, `"FLAT50"` pe ₹50 off (par final total `0` se kam na ho).
4. 18% GST lagao discounted amount pe aur clean receipt dict return karo.

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Ye problem ek saath dekhne mein bada lag raha hai: validation + subtotal + discount + tax + response format.
- *If I put all this in one function:* Nested `if-else` aur loops mix ho jayenge, debug karna mushkil hoga!
- *So I decide:* Ise **4 chhote functions** mein tod do:
  1. `validate_order(order)` → sirf `True/False` ya error message batayega.
  2. `calculate_subtotal(items)` → sirf `items` ka sum nikalega.
  3. `apply_coupon(subtotal, coupon)` → sirf discount ghatayega.
  4. `generate_bill(order)` → in teeno ko sequence mein call karke GST + final dict banayega!

---

## 3. Plain-English Steps
1. `validate_order(order)` se check karo ki order valid hai ya nahi; invalid ho toh turant error return karo.
2. `subtotal = calculate_subtotal(order["items"])` nikalo.
3. `after_discount = apply_coupon(subtotal, order.get("coupon"))` nikalo.
4. `gst = round(after_discount * 0.18, 2)` aur `final_total = round(after_discount + gst, 2)` nikalo.
5. Receipt dictionary return karo.

---

## 4. Pseudocode
```text
FUNCTION validate_order(order):
    IF items empty: RETURN FALSE
    FOR EACH item IN items:
        IF item.price <= 0 OR item.qty <= 0: RETURN FALSE
    RETURN TRUE

FUNCTION calculate_subtotal(items):
    total = 0
    FOR EACH item IN items:
        total += item.price * item.qty
    RETURN total

FUNCTION apply_coupon(subtotal, coupon):
    IF coupon == "SAVE10": RETURN subtotal * 0.90
    IF coupon == "FLAT50": RETURN max(0, subtotal - 50)
    RETURN subtotal

FUNCTION generate_bill(order):
    IF NOT validate_order(order): RETURN {"error": "Invalid order"}
    subtotal = calculate_subtotal(order["items"])
    discounted = apply_coupon(subtotal, order.get("coupon"))
    gst = round(discounted * 0.18, 2)
    RETURN {"subtotal": subtotal, "discounted": discounted, "gst": gst, "total": round(discounted + gst, 2)}
```

---

## 5. Dry Run Table
Input: `items = [Book: 200x2, Pen: 20x5]`, `coupon = "SAVE10"`

| Step | Function Called | Input | Output |
|---|---|---|---|
| 1 | `validate_order` | `order` | `True` |
| 2 | `calculate_subtotal` | `items` | `400 + 100 = 500` |
| 3 | `apply_coupon` | `500, "SAVE10"` | `450.0` |
| 4 | GST & Total | `450.0` | `gst = 81.0`, `total = 531.0` |

---

## 6. Final Code (Python)
```python
def validate_order(order):
    items = order.get("items", [])
    if not items:
        return False
    for item in items:
        if item.get("price", 0) <= 0 or item.get("qty", 0) <= 0:
            return False
    return True


def calculate_subtotal(items):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total


def apply_coupon(subtotal, coupon):
    if coupon == "SAVE10":
        return round(subtotal * 0.90, 2)
    if coupon == "FLAT50":
        return max(0, subtotal - 50)
    return subtotal


def generate_bill(order):
    # Har step ek alag clean function hai -> main flow padhne mein English jaisa hai!
    if not validate_order(order):
        return {"error": "Invalid order"}

    subtotal = calculate_subtotal(order["items"])
    discounted = apply_coupon(subtotal, order.get("coupon"))
    gst = round(discounted * 0.18, 2)

    return {
        "subtotal": subtotal,
        "discounted": discounted,
        "gst": gst,
        "total": round(discounted + gst, 2),
    }


sample_order = {
    "items": [{"name": "Book", "price": 200, "qty": 2}, {"name": "Pen", "price": 20, "qty": 5}],
    "coupon": "SAVE10",
}
print(generate_bill(sample_order))
```

---

## 7. Common Mistakes Beginners Make
1. **Ek hi "God Function" mein 100 lines likh dena:** Ek chhota bug aane pe poora function todna padta hai.
2. **Functions mein `print()` use karna `return` ki jagah:** `print()` sirf screen pe dikhata hai, agla function us value ko use nahi kar sakta! Hamesha `return` karo.
3. **Global variables mutate karna:** Har function ko uska input parameters se do aur output `return` se lo.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Divide & Conquer via Single-Responsibility Helper Functions**
- **3 Similar Problems:**
  1. Strong Password Checker (3 helpers: `has_upper`, `has_digit`, `has_special`).
  2. Student Grade Report Generator (`validate_marks`, `calc_average`, `assign_grade`).
  3. ATM Withdrawal System (`check_balance`, `check_daily_limit`, `dispense_notes`).

---

## 9. Backend Connection
Real Python backend (FastAPI / Django / Flask) mein **Service Layer** bilkul aise hi likhi jaati hai:
- `route` → calls `validate_payload()` → calls `compute_pricing()` → calls `save_order()` → returns JSON response.
Har helper ko alag se unit-test (`pytest`) karna aasan ho jata hai!

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek `is_strong_password(pwd)` function banao jo 3 chhote helper functions call kare: `has_min_length(pwd)`, `has_digit(pwd)`, `has_upper(pwd)`.
2. **Easy-Medium:** Ek `analyze_marks(marks_list)` function banao jo `clean_valid_marks` (0–100 filter), `get_average`, aur `get_grade` helpers use karke summary dict return kare.
3. **Medium:** Ek `process_atm_withdrawal(balance, amount, daily_used)` modular system likho jisme `is_multiple_of_100`, `has_sufficient_balance`, aur `within_daily_limit` (limit `10000`) helpers hon.

*(Solutions: [solutions.md](./solutions.md))*
