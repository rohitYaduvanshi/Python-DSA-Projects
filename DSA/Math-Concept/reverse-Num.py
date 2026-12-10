# Reversing the number

def reverse_Num(n):
    rev = 0
    while(n>0):
        lastNum = n % 10
        rev = (rev * 10) + lastNum
        n = n//10
    return rev

n = 9877
print(reverse_Num(n))