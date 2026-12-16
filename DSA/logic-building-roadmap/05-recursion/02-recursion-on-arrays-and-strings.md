# 02 — Recursion on Arrays & Strings Pattern

> **Pattern First:** Array/String pe recursion chalane ke 2 tarike hain:  
> 1. **Index-based (`idx` parameter):** `idx == len(arr)` base case, aur har call mein `idx + 1` pass karo (fast & memory-friendly!).  
> 2. **Include / Exclude (Subsequences):** Har character pe 2 choices: *"Isko lena hai"* ya *"Isko chhodna hai"*.

---

## 1. Problem Statement
Ek string `s` di gayi hai (e.g., `"abc"`). Recursion use karke iske **saare subsequences** ki list return karo (`['', 'c', 'b', 'bc', 'a', 'ac', 'ab', 'abc']`).

---

## 2. How To Think (Mind Conversation)
- *First I ask:* Input `"abc"`. Output saare possible combinations jo order maintain karein (`2^3 = 8` strings).
- *Base Case:* Agar string empty `""` ho jaye, toh kitne subsequences honge? Ek empty string `['']`!
- *Recursive Leap of Faith:* Maan lo main pehla character `'a'` alag rakh deta hoon, aur baaki `"bc"` ke liye recursion mujhe `['', 'c', 'b', 'bc']` laakar de deta hai (`small_ans`).
- *How do I combine `'a'` with `small_ans`?*
  - Choice 1 (Exclude `'a'`): `small_ans` ke saare items waise hi rahenge → `['', 'c', 'b', 'bc']`.
  - Choice 2 (Include `'a'`): `small_ans` ke har item ke aage `'a'` laga do → `['a', 'ac', 'ab', 'abc']`.
  - Dono ko mila do → total 8 subsequences!

---

## 3. Plain-English Steps
1. **Base Case:** Agar `s == ""`, return `[""]`.
2. `first = s[0]` nikalo, aur `small_ans = subsequences(s[1:])` call karo.
3. Ek empty list `res = []` banao.
4. `small_ans` ke har `item` ko `res` mein add karo (exclude case).
5. `small_ans` ke har `item` ke aage `first` jod kar (`first + item`) `res` mein add karo (include case).
6. `res` return karo.

---

## 4. Pseudocode
```text
FUNCTION subsequences(s):
    IF s == "":
        RETURN [""]

    first = s[0]
    small_ans = subsequences(s[1:])
    res = []

    FOR EACH item IN small_ans:
        APPEND item TO res
        APPEND (first + item) TO res

    RETURN res
```

---

## 5. Dry Run Table
Input: `s = "ab"`

| Call | `s` | `first` | `small_ans` | Returned `res` |
|---|---|---|---|---|
| `subsequences("")` | `""` | — | — | `[""]` |
| `subsequences("b")` | `"b"` | `'b'` | `[""]` | `["", "b"]` |
| `subsequences("ab")` | `"ab"` | `'a'` | `["", "b"]` | `["", "a", "b", "ab"]` |

---

## 6. Final Code (Python)
```python
def subsequences(s):
    # Base case: empty string ka sirf ek subsequence hota hai -> ""
    if s == "":
        return [""]

    first = s[0]
    small_ans = subsequences(s[1:])  # Baaki string ke subsequences le aao

    res = []
    for item in small_ans:
        res.append(item)           # Exclude first character
        res.append(first + item)   # Include first character

    return res


print(subsequences("abc"))
```

---

## 7. Common Mistakes Beginners Make
1. **Base case mein `[]` return kar dena `[""]` ki jagah:** Agar `[]` return kiya toh `for item in small_ans:` ek baar bhi nahi chalega aur final answer `[]` aa jayega!
2. **String slicing (`s[1:]`) se har call mein copy banti hai:** Small strings (`n <= 20`) ke liye theek hai, par array index search/check mein `idx` pass karna better hota hai.
3. **Include aur Exclude dono cases bhool kar sirf ek hi branch chalana.**

---

## 8. Pattern & 3 Similar Problems
- **Pattern:** **Include / Exclude (Pick / Not-Pick) Recursion**
- **3 Similar Problems:**
  1. All subsets of an array (`[1, 2, 3]`).
  2. Remove all occurrences of a character `'x'` from a string recursively.
  3. Generate all valid parentheses (`n` pairs).

---

## 9. Backend Connection
- **Feature Flag / Permission Combinations Testing:** Automated test suites mein saare possible config combinations generate karna.
- **Query / Filter Combinations:** Search engine mein optional filters ke subsets generate karna ya rule engines mein decision trees evaluate karna.

---

## 10. Practice Problems (Try Without Looking at Solutions!)
1. **Easy:** Index-based recursion se check karo ki array `arr` **sorted** hai ya nahi (`is_sorted(arr, idx=0)`).
2. **Easy-Medium:** Recursion se ek string `s` se saare `'a'` characters remove karo (`remove_a("baccad")` → `"bccd"`).
3. **Medium:** Index-based recursion (`left, right`) se check karo ki string `s` **palindrome** hai ya nahi.

*(Solutions: [solutions.md](./solutions.md))*
