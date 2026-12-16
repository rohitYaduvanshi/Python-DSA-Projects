# 01 — Input Validation & Pagination Pattern (Backend Essentials)

> **Pattern First:**  
> - **Input Validation:** Kabhi user/frontend ke data pe bharosa mat karo — Guard Clauses se `type`, `empty`, aur `range` check karke errors collect karo.  
> - **Pagination:** Ek badi list mein se sirf ek page dikhane ka universal formula:  
>   `start = (page - 1) * limit` | `end = start + limit` | `items[start:end]`

---

## 1. Problem Statement
Tumhare paas backend mein `items = ["p1", "p2", "p3", "p4", "p5", "p6", "p7"]` hain. Ek `paginate(items, page, limit)` function likho jo:
- Validate kare ki `page >= 1` aur `1 <= limit <= 50` (warna error dict return kare).
- Exact us page ke items, `total_items`, `total_pages`, aur `has_next` return kare!

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `items`, `page`, `limit`. Output ek pagination response dict.
- *Guard Clause:* Agar `page < 1` ya `limit < 1` ya `limit > 50` toh server crash ya ulta slice nahi hona chahiye → error return karo!
- *Math for `start` and `end`:*
  - `page = 1, limit = 3` → indices `0, 1, 2` → `start = (1 - 1) * 3 = 0`, `end = 0 + 3 = 3`.
  - `page = 2, limit = 3` → indices `3, 4, 5` → `start = (2 - 1) * 3 = 3`, `end = 3 + 3 = 6`.
- *Total Pages:* Agar `7` items aur `limit = 3`, toh `3 + 3 + 1` → `3` pages! Formula: `(total + limit - 1) // limit` (ceiling division without float bugs!).
- *`has_next`:* Agar `page < total_pages`, toh `True`, warna `False`.

---

## 3. Plain-English Steps
1. Validate karo ki `page >= 1` aur `1 <= limit <= 50`. Invalid ho toh error return karo.
2. `total = len(items)` nikalo.
3. `total_pages = (total + limit - 1) // limit` (agar `total == 0` toh `0`).
4. `start = (page - 1) * limit`, `end = start + limit`.
5. `data = items[start:end]` slice karo aur metadata dict ke saath return karo.

---

## 4. Pseudocode
```text
FUNCTION paginate(items, page, limit):
    IF page < 1 OR limit < 1 OR limit > 50:
        RETURN {"error": "Invalid page or limit"}

    total = length(items)
    total_pages = (total + limit - 1) // limit
    start = (page - 1) * limit
    end = start + limit

    RETURN {
        "data": items[start:end],
        "page": page,
        "limit": limit,
        "total_items": total,
        "total_pages": total_pages,
        "has_next": page < total_pages
    }
```

---

## 5. Dry Run Table
Input: `items = ["p1".."p7"]` (`total = 7`), `page = 2, limit = 3`

| Step | Calculation | Value |
|---|---|---|
| Validate | `page >= 1` & `1 <= 3 <= 50` | Valid |
| `total_pages` | `(7 + 3 - 1) // 3 = 9 // 3` | `3` |
| `start` | `(2 - 1) * 3` | `3` |
| `end` | `3 + 3` | `6` |
| `items[3:6]` | — | `["p4", "p5", "p6"]` |
| `has_next` | `2 < 3` | `True` |

---

## 6. Final Code (Python)
```python
def paginate(items, page=1, limit=10):
    # Guard clause: invalid pagination params ko roko (DoS protection: max limit=50)
    if not isinstance(page, int) or not isinstance(limit, int):
        return {"error": "page and limit must be integers"}
    if page < 1 or limit < 1 or limit > 50:
        return {"error": "page must be >= 1 and limit between 1 and 50"}

    total = len(items)
    # Ceiling division: bina math.ceil float conversion ke exact total pages
    total_pages = (total + limit - 1) // limit if total > 0 else 0

    start = (page - 1) * limit
    end = start + limit

    return {
        "data": items[start:end],
        "page": page,
        "limit": limit,
        "total_items": total,
        "total_pages": total_pages,
        "has_next": page < total_pages,
    }


print(paginate(["p1", "p2", "p3", "p4", "p5", "p6", "p7"], page=2, limit=3))
```

---

## 7. Common Mistakes Beginners Make
1. **`start = page * limit` likh dena:** `page = 1` pe index `0` miss ho jayega! Hamesha `(page - 1) * limit`.
2. **Max `limit` cap na lagana:** User `?limit=1000000` bhej de toh server/DB crash ho sakta hai!
3. **`total == 0` pe `has_next` ya `total_pages` test na karna:** Empty list edge case hamesha test karo.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Guard Validation + Offset/Limit Slicing**
- **3 Similar Problems:**
  1. SQL `LIMIT` & `OFFSET` query builder (`OFFSET = (page - 1) * limit`).
  2. Validate registration payload (`name`, `email`, `age` errors list collect karna).
  3. Chunking a big list into batches of size `k` (e.g., sending 100 emails per batch).

---

## 9. Backend Connection
Har REST API (`GET /products?page=2&limit=20`, `GET /users`, `GET /orders`) mein yahi exact math aur response structure (`data`, `total_items`, `total_pages`, `has_next`) use hota hai!

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek `validate_user_signup(data)` function likho jo check kare: `username` non-empty string (`len >= 3`), `email` mein `"@"` aur `"."` ho, aur `age >= 18` ho — saari errors ek list mein return karo.
2. **Easy-Medium:** Ek list `records` ko size `batch_size` ke **chunks** (list of lists) mein split karo (`chunk_list([1,2,3,4,5], 2)` → `[[1,2], [3,4], [5]]`).
3. **Medium:** Cursor-based pagination banao: `items = [{"id": 1}, {"id": 2}, ...]` mein `after_id` aur `limit` do, aur `after_id` ke baad ke `limit` items + `next_cursor` return karo.

*(Solutions: [solutions.md](./solutions.md))*
