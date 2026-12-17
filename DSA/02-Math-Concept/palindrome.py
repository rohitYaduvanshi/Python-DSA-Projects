# Checking palindrome

def check_Palindrome(n):
    rev = 0
    while(n>0):
        lastDigit = n%10
        rev = (rev * 10) + lastDigit
        n = n//10
    return rev
def palindrome(n,rev):
    if n == rev:
        return "True"
    return "False"




n = 127
print(palindrome(n,check_Palindrome(n)))


def is_palindrome(n):
    original = n
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return original == rev

print(is_palindrome(121))  
print(is_palindrome(127))  

