# 02 — Mistakes Log Template (Apni Galtiyon Ko Teacher Banao)

Jab bhi koi problem galat ho, TLE aaye, ya blank ho jao — **use bhoolo mat, yahan 2 line likh lo**.  
Har Sunday 15 minute apna Mistakes Log padho — same galti dobara kabhi nahi hogi!

---

## 📋 Mistakes Log Table

| Date | Problem Name | Pattern | Galti Kya Hui? (Root Cause) | Fix / Rule To Remember | Revised? (1d / 3d / 7d) |
|---|---|---|---|---|---|
| `2026-12-16` | *Example: Second Largest* | Running Best | `largest = 0` rakha tha, negative list pe fail hua | Hamesha `float('-inf')` ya `arr[0]` se initialize karo | [x] 1d [ ] 3d [ ] 7d |
| `YYYY-MM-DD` | | | | | [ ] 1d [ ] 3d [ ] 7d |
| `YYYY-MM-DD` | | | | | [ ] 1d [ ] 3d [ ] 7d |
| `YYYY-MM-DD` | | | | | [ ] 1d [ ] 3d [ ] 7d |
| `YYYY-MM-DD` | | | | | [ ] 1d [ ] 3d [ ] 7d |

---

## 🏷️ Common Root Cause Tags
- `[INIT]` — Loop ke andar initialize kiya / galat initial value (`0` vs `1` vs `-inf`)
- `[OFF-BY-1]` — `<` vs `<=` ya `range(n)` vs `range(n+1)` galti
- `[EDGE]` — Empty list `[]`, `n=0`, single element, ya negative numbers miss kiye
- `[BLANK]` — Pattern pehchan nahi paya (dry run nahi kiya tha)
- `[UPDATE]` — `while` loop mein variable update bhool gaya
