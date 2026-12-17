# 06-Functions-and-Modular-Thinking — Practice Solutions

### 1. Modular Password Checker
```python
def has_min_length(pwd, min_len=8):
    return len(pwd) >= min_len

def has_digit(pwd):
    return any(ch.isdigit() for ch in pwd)

def has_upper(pwd):
    return any(ch.isupper() for ch in pwd)

def is_strong_password(pwd):
    return has_min_length(pwd) and has_digit(pwd) and has_upper(pwd)
```

### 2. Student Marks Analyzer
```python
def clean_valid_marks(marks):
    return [m for m in marks if 0 <= m <= 100]

def get_average(marks):
    return round(sum(marks) / len(marks), 2) if marks else 0

def get_grade(avg):
    if avg >= 90: return "A"
    if avg >= 75: return "B"
    if avg >= 50: return "C"
    return "F"

def analyze_marks(marks):
    valid = clean_valid_marks(marks)
    if not valid:
        return {"error": "No valid marks"}
    avg = get_average(valid)
    return {"count": len(valid), "average": avg, "grade": get_grade(avg)}
```

### 3. Modular ATM Withdrawal
```python
def is_multiple_of_100(amount):
    return amount > 0 and amount % 100 == 0

def has_sufficient_balance(balance, amount):
    return balance >= amount

def within_daily_limit(daily_used, amount, limit=10000):
    return (daily_used + amount) <= limit

def process_atm_withdrawal(balance, amount, daily_used):
    if not is_multiple_of_100(amount):
        return {"status": "failed", "reason": "Amount must be multiple of 100"}
    if not has_sufficient_balance(balance, amount):
        return {"status": "failed", "reason": "Insufficient balance"}
    if not within_daily_limit(daily_used, amount):
        return {"status": "failed", "reason": "Daily limit exceeded"}
    return {"status": "success", "new_balance": balance - amount}
```
