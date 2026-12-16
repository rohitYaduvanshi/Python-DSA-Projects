# 03 — What To Do When You Blank (Emergency Rescue Plan)

Interview ya coding test mein dimaag bilkul blank ho gaya? Code ka ek word bhi yaad nahi aa raha?  
**Panic mat karo.** Ye 5-minute rescue protocol follow karo:

---

## 🚨 5-Minute Blank Rescue Protocol

### Step 1: Code bhool jao, Insan ban jao (60 seconds)
Screen se nazar hatao aur khud se poochho:
> *"Agar mera dost mujhe ye problem bina computer ke solve karne bole, toh main pen-paper pe kaise karunga?"*

Example: *"Find second largest number in `[4, 9, 2, 7]`"*  
Insaan kaise karega?  
- Pehle `4` dekha → abhi sabse bada `4`.
- Phir `9` dekha → `9 > 4`, toh sabse bada `9`, aur purana `4` second largest ban gaya!
- Phir `2` dekha → chhota hai, ignore.
- Phir `7` dekha → `9` se chhota par `4` se bada → second largest `7`!

Bas! Tumne algorithm bana liya.

### Step 2: Ek chhota input likho (30 seconds)
Bade inputs (`[12, 45, 23, 89, 10, 34]`) mat lo. Sirf **3 ya 4 elements** lo: `[4, 9, 2]`.

### Step 3: Brute Force bolo (60 seconds)
Khud se bolo: *"Sabse dumb, slow tarika kya hai?"*
- Sort kar do aur second last le lo? Haan, kaam karta hai!
- Nested loop laga ke har pair check kar lo? Haan, kaam karta hai!
> **Rule:** Slow working solution >>> Blank screen.

### Step 4: Repeated kaam dhoondho (60 seconds)
Dekho ki tumhare dumb tarike mein kaunsi cheez baar-baar repeat ho rahi hai:
- Baar-baar list mein search kar rahe ho? → **Set / HashMap** use karo.
- Baar-baar subarray ka sum nikal rahe ho? → **Prefix Sum / Sliding Window** use karo.
- Sorted list mein dhoondh rahe ho? → **Binary Search / Two Pointers** use karo.

### Step 5: Master Checklist chalao (90 seconds)
`01-master-checklist.md` ke 6 steps likho:
1. Input / Output
2. Variables
3. Initialization
4. One step
5. Update
6. Stop condition

---

## 💬 Yaad Rakhne Wali Baat
Blank hona **normal** hai — senior developers bhi naye problems dekh ke 1–2 minute rukte hain.  
Fark sirf itna hai ki unke paas **start karne ka system** hota hai. Ab tumhare paas bhi hai!
