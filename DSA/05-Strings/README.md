# 05 — Strings (Immutability, Patterns & Interview Guide)

---

## 1. String Kya Hai & Python Mein Kaise Kaam Karta Hai?

- **Sequence of Unicode Characters:** Python mein `str` **immutable** hoti hai (ek baar ban gayi toh `s[0] = 'a'` nahi kar sakte — `TypeError` aayega!).
- **Hidden `O(n^2)` Trap:** Agar loop mein `res = res + ch` karoge, toh har baar **poori nayi string copy** hogi (`1 + 2 + ... + n = O(n^2)`!).
- **Pro Fix:** Characters ko ek `list` mein `.append()` karo aur end mein `"".join(chars)` karo → **`O(n)`**!

---

## 2. Core Patterns & Templates

### Pattern A: Frequency Counting (`dict` / 26-size Array)
- **Kaise Kaam Karta Hai:** Har character ki count store karo → Anagrams, First Unique Char, Permutation in String.
```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in t:
        if freq.get(ch, 0) == 0:
            return False
        freq[ch] -= 1
    return True
```

### Pattern B: Two Pointers on Strings (Palindrome / Reverse)
- **Kaise Kaam Karta Hai:** `left = 0, right = len(s) - 1` se andar ki taraf compare karo (`O(n)` time, `O(1)` space).

### Pattern C: Variable Sliding Window (Substring Problems)
- **Kaise Kaam Karta Hai:** `seen = set()` ya `freq = {}` ke saath `[left..right]` window chalao (Longest Substring Without Repeating Characters).

---

## 3. Kahan Use Karein & Interview Benefit
- **Trigger Words:** *"Palindrome"*, *"Anagram"*, *"Substring"*, *"Non-repeating"*, *"Group words"*, *"Pattern matching"*.
- **Interview Benefit:** `"".join()` aur Sliding Window / HashMap use karne se `O(n^2)` string problems **`O(n)`** mein solve hote hain.

---

## 4. Top Interview Questions (Easy → Hard)
1. **Easy:** Valid Palindrome, Valid Anagram, Reverse Words in a String, First Unique Character.
2. **Medium:** Longest Substring Without Repeating Characters, Group Anagrams, Longest Palindromic Substring.
3. **Hard:** Minimum Window Substring.

---

## 5. Common Mistakes
- Loop mein `s += ch` use karna (`O(n^2)`).
- Case-sensitivity (`'A'` vs `'a'`) aur spaces/punctuation ignore karna bhool jana.

---

## 🎤 How To Explain in an Interview (Speakable English Lines)
- **Immutability & Join:** *"In Python, strings are immutable, so concatenating inside a loop creates a new copy each time and becomes O(n²). Instead, I collect characters in a list and use `''.join()` at the end to keep it O(n)."*
- **Choosing a Pattern:** *"To check anagrams or character frequencies, I'll use a hash map in O(n) time; for palindromes, I'll use two pointers from both ends for O(1) extra space."*

---

## 🏢 Company-Wise Practice Sheet (Service + Product Companies)

| LC # | Question Name | Difficulty | Service Companies | Product Companies | Where to Practice |
|---|---|---|---|---|---|
| **LC 242** | Valid Anagram | Easy | TCS NQT, Wipro, Accenture | Amazon, Google, Uber | LeetCode / GFG |
| **LC 14** | Longest Common Prefix | Easy | TCS, Infosys, Cognizant | Amazon, Google, Adobe | LeetCode / GFG |
| **LC 13** | Roman to Integer | Easy | TCS NQT, Accenture, Wipro | Amazon, Microsoft | LeetCode / GFG |
| **LC 387** | First Unique Character in a String | Easy | Infosys, Cognizant, Capgemini | Amazon, Goldman Sachs | LeetCode / GFG |
| **LC 151** | Reverse Words in a String | Medium | TCS, Infosys, Wipro | Microsoft, Amazon | LeetCode / GFG |
| **LC 3** | Longest Substring Without Repeating Characters | Medium | TCS Digital, Infosys PP | Amazon, Google, Microsoft | LeetCode / NeetCode 150 |
| **LC 49** | Group Anagrams | Medium | TCS Prime, Infosys | Amazon, Google, Meta | LeetCode / NeetCode 150 |
| **LC 5** | Longest Palindromic Substring | Medium | Infosys PP | Amazon, Microsoft, Adobe | LeetCode / GFG |
