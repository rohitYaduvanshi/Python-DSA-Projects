def fact(num):
    if num == 1 or num == 0:
        return 1
    return num * fact(num -1)



def sum_of_natural_numbers(n):
    if n <= 1:
        return n
    return n + sum_of_natural_numbers(n-1)


def Number_of_digits(n):
    if (1 <= n <= 9):
        return 1
    elif (n == 0):
        return 1

    smallNumber = int(n/10)

    smallAnswer = Number_of_digits(smallNumber)
    ans = 1 + smallAnswer

    return ans

def fibonacci(number):
    if (number == 0):
        return 1
    if (number == 1):
        return 1
    
    last = fibonacci(number-1)
    second_last = fibonacci(number-2)

    ans = last + second_last

    return ans

print(fibonacci(4))


# Head Vs Tail Recursion

def Factorial  (n, accumulator = 1):
    if (n==0):
        return accumulator
    accumulator *= n
    return Factorial(n-1,accumulator)

print(Factorial(4))


# Write a program to print 1 to n
def printing_one_toN(n):
    if n <= 0:
        return 
    printing_one_toN(n-1)
    print(n)

printing_one_toN(10)

print("==============")
print("==============")


def printing_one_toN(n):
    if n <= 0:
        return 
    print(n)
    printing_one_toN(n-1)
    
def digitCounter(n):
    if n==0:
        return 0
    smallAns = digitCounter(n//10)
    return 1 + smallAns



def oddFinderCount(n):
    if n == 0:
        return 0
    smallAns = oddFinderCount(n // 10)
    if (n % 10) % 2 == 1:
        return 1 + smallAns
    return smallAns
 
print(oddFinderCount(10093))


def checkPrime(n):
    for i in range(2,n-1):
        if n%i==0:
            return f"Prime"
        else:
            return f"not Prime "
'''
1,2,3,4,5,6,7,8,9   1->(n) 
2->(n-1)
'''
print(checkPrime(9))

'''
Define function(number)
   iteration starts from (2, (n-1)) which means -> 2,3,4,5,6,7,8,
       start if
               n%i==0 if output come 0 then this number will be not prime
               return "Not Prime"
            otherwise
                return "Prime
        End if
'''


def checkPrime(n):
    for i in range(2,n/2):
        if n%i==0:
            return f"Not Prime"
        else:
            return f"Prime "


print("\n"*2)


def Fac(n):
    if n==0:
        return 1
    return n * Fac(n-1)

print(Fac(5))


