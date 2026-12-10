# Armstrong

def checkArmstrong_Num(n):
    original = n

    digit = len(str(n))
    sum = 0

    while(n>0):
        lastDigit = n%10
        sum += lastDigit ** digit
        n = n//10

    return sum == original

n = 372
print(checkArmstrong_Num(n))     
print(checkArmstrong_Num(153))  
print(checkArmstrong_Num(1634)) 
print(checkArmstrong_Num(372))   