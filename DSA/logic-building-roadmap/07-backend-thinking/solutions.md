# 07-Backend-Thinking — Practice Solutions

---

## Lesson 01: Validation & Pagination

### 1. User Signup Validator
```python
def validate_user_signup(data):
    errors = []
    username = str(data.get("username", "")).strip()
    email = str(data.get("email", "")).strip()
    age = data.get("age", 0)

    if len(username) < 3:
        errors.append("Username must be at least 3 characters")
    if "@" not in email or "." not in email:
        errors.append("Invalid email format")
    if not isinstance(age, int) or age < 18:
        errors.append("Age must be an integer >= 18")

    return {"valid": len(errors) == 0, "errors": errors}
```

### 2. Chunk List into Batches
```python
def chunk_list(records, batch_size):
    if batch_size <= 0:
        return []
    return [records[i : i + batch_size] for i in range(0, len(records), batch_size)]
```

### 3. Cursor-Based Pagination
```python
def cursor_paginate(items, after_id=None, limit=3):
    start_idx = 0
    if after_id is not None:
        for i, item in enumerate(items):
            if item["id"] == after_id:
                start_idx = i + 1
                break
    page_items = items[start_idx : start_idx + limit]
    next_cursor = page_items[-1]["id"] if (start_idx + limit) < len(items) and page_items else None
    return {"data": page_items, "next_cursor": next_cursor}
```

---

## Lesson 02: Search, Filter & Rate Limiting

### 1. Case-Insensitive Search
```python
def search_products(products, query):
    q = query.strip().lower()
    return [p for p in products if q in p["name"].lower()]
```

### 2. Multi-Filter Products
```python
def filter_products(products, category=None, max_price=None, in_stock=None):
    res = []
    for p in products:
        if category is not None and p["category"].lower() != category.lower():
            continue
        if max_price is not None and p["price"] > max_price:
            continue
        if in_stock is not None and p["in_stock"] != in_stock:
            continue
        res.append(p)
    return res
```

### 3. Logger Rate Limiter
```python
class Logger:
    def __init__(self):
        self.last_seen = {}

    def should_print(self, timestamp, message):
        if message in self.last_seen and (timestamp - self.last_seen[message]) < 10:
            return False
        self.last_seen[message] = timestamp
        return True
```

---

## Lesson 03: ID Gen, JSON Parsing & API Flow

### 1. Safe Nested JSON Getter
```python
def safe_get_nested(data, keys, default=None):
    curr = data
    for key in keys:
        if isinstance(curr, dict) and key in curr:
            curr = curr[key]
        else:
            return default
    return curr
```

### 2. Secure OTP & Password Generator
```python
import secrets
import string

def generate_otp(length=6):
    return "".join(secrets.choice(string.digits) for _ in range(length))

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(chars) for _ in range(length))
```

### 3. Place Order API Flow
```python
def place_order_api(payload, inventory):
    item = str(payload.get("item", "")).strip().lower()
    qty = payload.get("qty", 0)

    if not item or not isinstance(qty, int) or qty <= 0:
        return {"status": 400, "error": "Valid item and positive qty required"}
    if item not in inventory:
        return {"status": 404, "error": "Item not found"}
    if inventory[item] < qty:
        return {"status": 409, "error": "Insufficient stock"}

    inventory[item] -= qty
    return {
        "status": 201,
        "message": "Order placed",
        "data": {"item": item, "qty": qty, "remaining_stock": inventory[item]},
    }
```
