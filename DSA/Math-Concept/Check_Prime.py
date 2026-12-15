# Checking Prime Number

def check_Prime(n):
    count = 0
    for i in range(1,n+1):
        if n%i == 0:
            count += 1
    if count==2:
        return True
    return False

n = 10
print(check_Prime(n))

from math import isqrt
def checkingPrime(n):
    cnt = 0
    for i in range(1, isqrt(n)+1):
        if n%i==0:
            cnt += 1
            if i != n//i:
                cnt += 1
    if cnt == 2:
        return True
    return False

n = 17
print(checkingPrime(n))


# Writing the pseudo code 
# Class - Kodnest

