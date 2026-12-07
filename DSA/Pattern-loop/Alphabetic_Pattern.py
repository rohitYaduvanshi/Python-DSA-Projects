# Alphabet Pattern Problems


def alpha_increasing_triangle(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(chr(65 + j), end="")
        print()


alpha_increasing_triangle(5)
'''
Output:
A
AB
ABC
ABCD
ABCDE
'''


def alpha_same_row_triangle(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(chr(64 + i), end="")
        print()


alpha_same_row_triangle(4)
'''
Output:
A
BB
CCC
DDDD
'''


def alpha_floyd_triangle(n):
    num = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(chr(64 + num), end="")
            num = 1 + num
        print()


alpha_floyd_triangle(4)
'''
Output:
A
BC
DEF
GHIJ
'''


def alpha_palindrome_pyramid(n):
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        ch = 0
        breakpoint_ = (2 * i + 1) // 2
        for j in range(2 * i + 1):
            print(chr(65 + ch), end="")
            if j < breakpoint_:
                ch += 1
            else:
                ch -= 1
        for j in range(n - i - 1):
            print(" ", end="")
        print()


alpha_palindrome_pyramid(5)
'''
Output:
    A    
   ABA   
  ABCBA  
 ABCDCBA 
ABCDEDCBA
'''


def alpha_reverse_start_triangle(n):
    for i in range(1, n + 1):
        for j in range(n - i, n):
            print(chr(65 + j), end="")
        print()


alpha_reverse_start_triangle(5)
'''
Output:
E
DE
CDE
BCDE
ABCDE
'''
