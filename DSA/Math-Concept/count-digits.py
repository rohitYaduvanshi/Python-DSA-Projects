

def countDigits(n):
    if n == 0:
        return 0
    smallAns = countDigits(n//10)
    return 1+ smallAns


n = 164
print(countDigits(n))

def count(n):
    cnt = 0
    while(n>0):
        cnt = cnt+ 1
        n = n//10
    return cnt

n = 1641
print(count(n))



from math import log10

def countAlgo(n):
    cnt = int(log10(n)+1)
    return cnt


n = 164167
print(countAlgo(n))

