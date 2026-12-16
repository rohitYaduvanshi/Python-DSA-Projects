# 03 — ID Generation, JSON Parsing & Complete API Flow

> **Pattern First:** Har clean backend endpoint sirf 4 steps ka pipeline hota hai:  
> **`Request -> Validate -> Process -> Response`**  
> Is pipeline ko kabhi mix mat karo — har stage ka apna kaam aur apna status code hota hai!

---

## 1. Problem Statement
Ek `create_user_api(request_payload, existing_users_db)` backend flow design karo jo:
1. **Request** JSON-like dict accept kare: `{"name": "  Rohit  ", "email": "ROHIT@GMAIL.COM", "role": "dev"}`.
2. **Validate** kare (`name` & `email` required, `email` duplicate na ho `existing_users_db` mein).
3. **Process** kare: spaces trim karo, email lowercase karo, aur unique ID generate karo (`"USR-0001"`, `"USR-0002"`, ...).
4. **Response** return kare proper status code (`201`, `400`, ya `409`) ke saath!

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Ye ek real API endpoint ka flow hai. Agar main saara logic ek saath likhu toh messy ho jayega.
- *So I break it into the 4-stage pipeline:*
  1. **Parse & Clean:** `name = payload.get("name", "").strip()`, `email = payload.get("email", "").strip().lower()`.
  2. **Validate (Guard Clauses):**
     - Missing/invalid `name` or `email` → `400 Bad Request`.
     - Email already exists in `existing_users_db` → `409 Conflict` (HashSet / loop check!).
  3. **Process (ID Generation):**
     - Next ID = `len(existing_users_db) + 1`, format as `f"USR-{next_num:04d}"` (`USR-0001`).
     - User object banao aur DB list mein save karo.
  4. **Response:** `{"status": 201, "message": "User created", "data": new_user}`.

---

## 3. Plain-English Steps
1. Payload se `name`, `email`, `role` safely `.get()` se nikalo aur sanitize (`.strip()`, `.lower()`) karo.
2. Validate karo: `name` non-empty ho aur `email` mein `"@"` ho → fail ho toh `400` response return karo.
3. Duplicate check: `existing_users_db` mein check karo kya `email` pehle se hai → ho toh `409` response return karo.
4. Unique ID `USR-XXXX` generate karo, `new_user` dict banao, aur DB mein append karo.
5. `201` success response return karo.

---

## 4. Pseudocode
```text
FUNCTION create_user_api(payload, db):
    name = trim(payload.get("name", ""))
    email = lower(trim(payload.get("email", "")))
    role = payload.get("role", "user")

    IF name == "" OR "@" NOT IN email:
        RETURN {"status": 400, "error": "Invalid name or email"}

    FOR EACH u IN db:
        IF u["email"] == email:
            RETURN {"status": 409, "error": "Email already registered"}

    new_id = format("USR-%04d", length(db) + 1)
    user = {"id": new_id, "name": name, "email": email, "role": role}
    APPEND user TO db

    RETURN {"status": 201, "data": user}
```

---

## 5. Dry Run Table
`db = []`, `payload = {"name": "  Rohit ", "email": "ROHIT@GMAIL.COM"}`

| Stage | Action | Result |
|---|---|---|
| 1. Parse/Clean | `strip()` & `lower()` | `name="Rohit"`, `email="rohit@gmail.com"` |
| 2. Validate | Non-empty & `"@"` present | Pass |
| 3. Duplicate Check | `db` is empty | Pass |
| 4. Process | `len(db) + 1 = 1` → `"USR-0001"` | Saved to `db` |
| 5. Response | Return dict | `{"status": 201, "data": {"id": "USR-0001", ...}}` |

---

## 6. Final Code (Python)
```python
def parse_user_payload(payload):
    # Safe JSON parsing: .get() use karo taaki missing key pe KeyError crash na ho
    return {
        "name": str(payload.get("name", "")).strip(),
        "email": str(payload.get("email", "")).strip().lower(),
        "role": str(payload.get("role", "user")).strip() or "user",
    }


def generate_user_id(db):
    return f"USR-{len(db) + 1:04d}"


def create_user_api(payload, db):
    # 1. Request -> Parse & Sanitize
    if not isinstance(payload, dict):
        return {"status": 400, "error": "Payload must be a JSON object"}
    clean = parse_user_payload(payload)

    # 2. Validate
    if not clean["name"] or "@" not in clean["email"]:
        return {"status": 400, "error": "Valid name and email are required"}

    # Duplicate email check (Conflict -> 409)
    existing_emails = {u["email"] for u in db}
    if clean["email"] in existing_emails:
        return {"status": 409, "error": "Email already exists"}

    # 3. Process
    new_user = {
        "id": generate_user_id(db),
        "name": clean["name"],
        "email": clean["email"],
        "role": clean["role"],
    }
    db.append(new_user)

    # 4. Response
    return {"status": 201, "message": "User created", "data": new_user}


users_db = []
print(create_user_api({"name": "  Rohit  ", "email": "ROHIT@GMAIL.COM"}, users_db))
print(create_user_api({"name": "Rohit", "email": "rohit@gmail.com"}, users_db))  # 409 Conflict
```

---

## 7. Common Mistakes Beginners Make
1. **`payload["name"]` direct access karna:** Key missing hone par `KeyError` se poora API `500 Internal Server Error` dega! Hamesha `.get()` use karo.
2. **Email case-sensitivity ignore karna:** `"Rohit@gmail.com"` aur `"rohit@gmail.com"` ko alag-alag treat kar lena → duplicate accounts ban jayenge!
3. **Har error pe `200 OK` bhej dena:** Proper HTTP status codes (`400`, `404`, `409`, `201`) use karna seekho.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **API Pipeline (`Request -> Validate -> Process -> Response`)**
- **3 Similar Problems:**
  1. Nested JSON parser (safely extract `user["address"]["city"]` without `KeyError`).
  2. Secure random password / OTP generator (`secrets` module).
  3. Order checkout API (`validate_cart -> check_stock -> deduct_stock -> return receipt`).

---

## 9. Backend Connection
Ye **exact architecture** har FastAPI, Flask, ya Django REST Framework route ki hoti hai. Agar tumhein ye 4-step pipeline clear hai, toh tum koi bhi CRUD endpoint cleanly likh sakte ho!

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek `safe_get_nested(data, keys, default=None)` function likho jo nested dict se safely value nikale (e.g., `safe_get_nested(user, ["address", "city"], "Unknown")`).
2. **Easy-Medium:** Python ke `secrets` module se ek `generate_otp(length=6)` aur `generate_password(length=12)` function likho.
3. **Medium:** Ek `place_order_api(payload, inventory)` flow likho jahan `inventory = {"book": 5, "pen": 10}` ho — validate karo ki requested `item` exist karta hai aur `qty <= stock` hai; valid hone par stock ghatakar `201` order receipt return karo!

*(Solutions: [solutions.md](./solutions.md))*
