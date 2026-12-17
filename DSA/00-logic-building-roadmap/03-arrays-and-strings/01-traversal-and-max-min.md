# 01 — Array Traversal & Running Best (Max / Min / Second Largest)

> **Pattern First:** Jab bhi list mein sabse bada, sabse chhota, ya second largest dhoondhna ho — use **Running Best Pattern**:  
> Pehle element se initialize karo (ya `-inf`), aur ek single pass (`O(n)`) mein har element ko compare karke best update karo.

---

## 1. Problem Statement
Ek list of integers `nums` di gayi hai. Bina `sort()` use kiye, list ka **Second Largest** unique element return karo. Agar second largest exist nahi karta (jaise `[5]` ya `[5, 5]`), toh `None` return karo.

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `nums = [4, 9, 2, 7, 9]`. Output kya hoga? `7` (kyunki `9` largest hai, aur `7` second largest).
- *Then I notice:* Agar main sort karoon toh `O(n log n)` lagega, lekin ek insaan ise **ek hi baar padh ke** solve kar sakta hai! Kaise?
- *So I decide:* Do variables rakhunga: `largest` aur `second`. Dono ko `-inf` (`float('-inf')`) se start karunga taaki negative numbers (`[-10, -3, -5]`) bhi handle ho jayein!
- *Now one step:* Jab naya number `x` aaye:
  - Case 1: `x > largest` → purana `largest` ab `second` ban jayega, aur `largest = x` ho jayega!
  - Case 2: `x < largest` aur `x > second` → sirf `second = x` update hoga (`x == largest` ko ignore karo taaki duplicate largest `second` na ban jaye!).

---

## 3. Plain-English Steps
1. Guard clause: agar `len(nums) < 2`, `None` return karo.
2. `largest = -infinity`, `second = -infinity` initialize karo.
3. Har `x` in `nums` ke liye:
   - Agar `x > largest`: `second = largest`, phir `largest = x`.
   - Else agar `second < x < largest`: `second = x`.
4. Loop ke baad agar `second` abhi bhi `-infinity` hai, toh `None` return karo, warna `second`.

---

## 4. Pseudocode
```text
FUNCTION second_largest(nums):
    IF length(nums) < 2:
        RETURN None

    largest = -INFINITY
    second = -INFINITY

    FOR EACH x IN nums:
        IF x > largest:
            second = largest
            largest = x
        ELSE IF x > second AND x < largest:
            second = x

    IF second == -INFINITY:
        RETURN None
    RETURN second
```

---

## 5. Dry Run Table
Input: `nums = [4, 9, 2, 7, 9]`

| Round | `x` | Condition | `largest` | `second` |
|---|---|---|---|---|
| Start | — | — | `-inf` | `-inf` |
| 1 | `4` | `4 > -inf` | `4` | `-inf` |
| 2 | `9` | `9 > 4` | `9` | `4` |
| 3 | `2` | `2 < 4` (ignore) | `9` | `4` |
| 4 | `7` | `4 < 7 < 9` | `9` | `7` |
| 5 | `9` | `9 == largest` (ignore) | `9` | `7` |

Final Return: **`7`**.

---

## 6. Final Code (Python)
```python
def second_largest(nums):
    # Guard clause: 2 elements se kam mein second largest possible nahi
    if len(nums) < 2:
        return None

    largest = float("-inf")
    second = float("-inf")

    for x in nums:
        if x > largest:
            second = largest  # Purana largest ab second largest ban gaya
            largest = x
        elif second < x < largest:
            # Duplicate largest (x == largest) ko skip karne ke liye x < largest zaroori hai
            second = x

    return None if second == float("-inf") else second


print(second_largest([4, 9, 2, 7, 9]))  # 7
print(second_largest([-10, -3, -5]))    # -5
print(second_largest([5, 5, 5]))        # None
```

---

## 7. Common Mistakes Beginners Make
1. **`largest = 0` se initialize karna:** Negative numbers `[-10, -3]` pe `0` hi answer aa jayega (jo list mein hai hi nahi!).
2. **`second = largest` update karna bhool jana** jab naya `largest` milta hai.
3. **Duplicate largest ko ignore na karna:** `[9, 9, 5]` mein `elif x > second` likhne par second `9` ban jayega; `x < largest` zaroori hai.

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Single-Pass Running Best (`O(n)` time, `O(1)` space)**
- **3 Similar Problems:**
  1. Check if array is sorted (`nums[i] >= nums[i-1]`).
  2. Best Time to Buy and Sell Stock (`min_price` track karo aur `max_profit = max(max_profit, price - min_price)`).
  3. Find difference between max and min element in one pass.

---

## 9. Backend Connection
- **Leaderboard / Top-N:** Gaming ya e-commerce analytics mein ek stream of scores/prices se top-1, top-2 metrics nikalne ke liye single-pass running best use hota hai bina poora dataset sort kiye.
- **Monitoring:** Server response times mein `min_latency`, `max_latency` ek hi pass mein track hote hain.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Ek list `nums` mein check karo ki kya array strictly non-decreasing (sorted) hai (`True/False`).
2. **Easy-Medium:** Stock prices list `[7, 1, 5, 3, 6, 4]` di hai. Ek baar buy aur ek baar sell karke **maximum profit** nikalo (`6 - 1 = 5`).
3. **Medium:** Ek array `nums` mein **maximum consecutive 1s** count karo (e.g., `[1, 1, 0, 1, 1, 1]` → `3`).

*(Solutions: [solutions.md](./solutions.md))*
