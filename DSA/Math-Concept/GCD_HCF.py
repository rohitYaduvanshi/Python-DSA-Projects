import math

def GCD_Hcf(n1,n2):
    
    mini = min(n1,n2)
    gcd = 1
    for i in range(1,mini+1):
        if n1%i==0 and n2%i == 0:
            gcd = i
    return gcd
n1 = 12
n2 = 18
print(GCD_Hcf(n1,n2))

# Complexity: O(min(n1, n2))

# Euclid ka algorithm

def EuclidAlgo(a,b):
    while b != 0:
        a,b = b, a % b
    return a
n1 = 17
n2 = 13
print(EuclidAlgo(n1,n2))

print(EuclidAlgo(48, 18))   # 6
print(EuclidAlgo(10, 10))   # 10
print(EuclidAlgo(5, 0))     # 5 (gcd(a, 0) = a)
print(EuclidAlgo(0, 5))     # 5


def fact(m):
    if m==0 or m == 1:
        return 1
    factorial  = m * fact(m-1)
    return factorial

print(fact(5))
        
    
