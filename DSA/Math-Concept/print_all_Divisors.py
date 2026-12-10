# Print all divisors

def print_divisors(n):
    for i in range(1,n+1):
        if n%i==0:
            print(i)
        else:
            pass

n = 36
print_divisors(n)


from math import isqrt

def print_divisors(n):
    small = []
    large = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            small.append(i)
            if i != n // i:
                large.append(n // i)
    return small + large[::-1]

n = 36
print(print_divisors(n))  # [1, 2, 3, 4, 6, 9, 12, 18, 36]