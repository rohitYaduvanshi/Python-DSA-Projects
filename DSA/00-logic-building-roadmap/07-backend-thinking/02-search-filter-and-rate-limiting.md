# 02 — Searching, Filtering & Rate Limiting Pattern

> **Pattern First:**  
> - **Search & Filter:** Har item ko list of conditions se pass karo; sirf jo saare active filters match karein unhe `res` mein rakho.  
> - **Rate Limiting (Sliding Window):** Har `user_id` ke timestamps ek list/queue mein rakho (`{user_id: [t1, t2, ...]}`). Nayi request pe `current_time - window` se purane timestamps hatao, phir check karo `len(timestamps) < max_requests`!

---

## 1. Problem Statement
Ek simple in-memory **Rate Limiter** banao: `allow_request(user_id, current_time, max_requests=3, window_sec=10)`.  
Har user `10` seconds ki window mein maximum `3` requests kar sakta hai. Agar allowed hai toh `True` return karo (aur request record karo), warna `False` (`429 Too Many Requests`).

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `user_id`, `current_time` (seconds mein), `max_requests = 3`, `window_sec = 10`. Output `True` ya `False`.
- *Kaunsa Data Structure?* Har `user_id` ke liye alag history chahiye → **HashMap (`requests = {}`)** jahan value us user ke recent timestamps ki list hogi!
- *One step:* Jab `user_id` ki request `t = 12` pe aayi (with `window = 10`):
  - `12 - 10 = 2` se pehle ya equal (`<= 2`) jitni bhi purani requests thin, woh expire ho chuki hain! Unhe hata do (ye **Sliding Window** pattern hai!).
  - Ab check karo: bache hue timestamps ki length `< 3` hai?
    - Haan → `t = 12` add karo aur `True` return karo.
    - Nahi (`>= 3`) → `False` return karo!

---

## 3. Plain-English Steps
1. `requests = {}` initialize karo (`user_id -> list of timestamps`).
2. `user_id` ke liye purane timestamps nikalo (`history = requests.get(user_id, [])`).
3. Sirf woh timestamps rakho jo `t > current_time - window_sec` hain (expired hatao).
4. Agar `len(valid) >= max_requests` → `requests[user_id] = valid` save karke `False` return karo.
5. Warna `valid.append(current_time)`, `requests[user_id] = valid` save karo, aur `True` return karo.

---

## 4. Pseudocode
```text
FUNCTION allow_request(requests_map, user_id, now, max_req=3, window=10):
    history = requests_map.get(user_id, [])
    cutoff = now - window
    valid = [t FOR t IN history IF t > cutoff]

    IF length(valid) >= max_req:
        requests_map[user_id] = valid
        RETURN FALSE

    APPEND now TO valid
    requests_map[user_id] = valid
    RETURN TRUE
```

---

## 5. Dry Run Table
`max_req = 2, window = 10`, User `"u1"`

| Call `now` | Old `history` | `cutoff = now - 10` | `valid` after cleanup | `len < 2`? | Result |
|---|---|---|---|---|---|
| `1` | `[]` | `-9` | `[]` | True | **True**, `[1]` |
| `4` | `[1]` | `-6` | `[1]` | True | **True**, `[1, 4]` |
| `6` | `[1, 4]` | `-4` | `[1, 4]` | False (`2 >= 2`) | **False** |
| `12` | `[1, 4]` | `2` | `[4]` (`1` expired!) | True | **True**, `[4, 12]` |

---

## 6. Final Code (Python)
```python
class RateLimiter:
    def __init__(self, max_requests=3, window_sec=10):
        self.max_requests = max_requests
        self.window_sec = window_sec
        self.requests = {}  # user_id -> list of valid timestamps

    def allow_request(self, user_id, current_time):
        history = self.requests.get(user_id, [])
        cutoff = current_time - self.window_sec

        # Sliding window: sirf active window ke timestamps rakho
        valid = [t for t in history if t > cutoff]

        if len(valid) >= self.max_requests:
            self.requests[user_id] = valid
            return False  # Rate limit exceeded (HTTP 429)

        valid.append(current_time)
        self.requests[user_id] = valid
        return True


rl = RateLimiter(max_requests=2, window_sec=10)
print(rl.allow_request("u1", 1))   # True
print(rl.allow_request("u1", 4))   # True
print(rl.allow_request("u1", 6))   # False (blocked)
print(rl.allow_request("u1", 12))  # True (t=1 expired)
```

---

## 7. Common Mistakes Beginners Make
1. **Purane timestamps delete karna bhool jana:** User hamesha ke liye block ho jayega!
2. **Global counter rakhna `user_id` ke bajay:** Ek user ke limit cross karne pe sabhi users block ho jayenge.
3. **Search/Filter mein case-sensitivity bhool jana:** `"Laptop"` search mein `"laptop"` match karne ke liye `.lower()` lagana zaroori hai.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **HashMap + Sliding Window**
- **3 Similar Problems:**
  1. Product search & multi-filter (`category`, `min_price`, `max_price`, `search_query`).
  2. Logger Rate Limiter (same message 10 sec mein dobara print na ho).
  3. Recent Calls Counter (`ping(t)` in last `3000ms`).

---

## 9. Backend Connection
- **API Gateway / Middleware (Redis + FastAPI/Django):** Brute-force login attacks aur API abuse rokne ke liye exactly yahi sliding-window rate limiter use hota hai (`HTTP 429 Too Many Requests`).
- **E-commerce Filter API:** `GET /products?q=shoe&category=sports&max_price=2000`.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek `search_products(products, query)` function likho jo product ke `"name"` mein case-insensitive substring match kare.
2. **Easy-Medium:** Multi-filter function `filter_products(products, category=None, max_price=None, in_stock=None)` likho jo sirf diye gaye (`not None`) filters apply kare.
3. **Medium:** `Logger` class banao jisme `should_print(timestamp, message)` method ho: agar same message pichle `10` seconds mein print hua hai toh `False`, warna `True`.

*(Solutions: [solutions.md](./solutions.md))*
