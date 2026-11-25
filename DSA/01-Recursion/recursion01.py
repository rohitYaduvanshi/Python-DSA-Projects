# find the number of digits 

def countDigit(n):
    '''
    number = 123
    123//10 = 12 again 12//10 = 1  again 1//10 = 0 
    count = 0
    for i in range(n-1):
        n//10
        count += 1
    '''

    count = 0
    while(n > 0):
        n = n//10
        count += 1
    return count

print(countDigit(11234523))

def reverseNum(n):
    '''
    if N(5) -> printing 5-4-3-2-1
    if rN(5) -> printing calling form the last number 1-2-3-4-5
    '''
    while(n>0):
        reverse = n%10
        reverse += 1
    return reverse

reverseNum(10)