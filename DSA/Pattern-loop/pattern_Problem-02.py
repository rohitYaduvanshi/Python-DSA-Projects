def alternating_binary_triangle(n):
    for i in range(1, n + 1):
        start = 1 if i % 2 == 1 else 0
        for j in range(i):
            print(start, end="")
            start = 1 - start
        print()


alternating_binary_triangle(5)
'''
Output:
1
01
101
0101
10101
'''


def alternating_binary_triangle_v2(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(1 if (i + j) % 2 == 1 else 0, end="")
        print()


alternating_binary_triangle_v2(5)
'''
Output:
1
01
101
0101
10101
'''


def number_crown_pattern(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        for j in range((n * 2) - (2 * i)):
            print(" ", end="")
        for j in range(i, 0, -1):
            print(j, end="")
        print()


number_crown_pattern(5)
'''
Output:
1        1
12      21
123    321
1234  4321
1234554321
'''


def floyds_number_triangle(n):
    start = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(start, end="")
            start = 1 + start
        print()


floyds_number_triangle(4)
'''
Output:
1
23
456
78910
'''


def hollow_diamond_star_frame(n):
    for i in range(n):
        for j in range(n - i):
            print("*", end="")
        for j in range(2 * i):
            print(" ", end="")
        for j in range(n - i):
            print("*", end="")
        print()
    for i in range(2, n + 1):
        for j in range(i):
            print("*", end="")
        for j in range(2 * (n - i)):
            print(" ", end="")
        for j in range(i):
            print("*", end="")
        print()


hollow_diamond_star_frame(5)
'''
Output:
**********
****  ****
***    ***
**      **
*        *
**      **
***    ***
****  ****
**********
'''


def butterfly_star_pattern(n):
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")
        for j in range(2 * (n - i)):
            print(" ", end="")
        for j in range(i):
            print("*", end="")
        print()
    for i in range(1, n + 1):
        for j in range(n - i):
            print("*", end="")
        for j in range(2 * i):
            print(" ", end="")
        for j in range(n - i):
            print("*", end="")
        print()


butterfly_star_pattern(4)
'''
Output:
*      *
**    **
***  ***
********
***  ***
**    **
*      *
'''


def hollow_square_star(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or i == n - 1 or j == n - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()


hollow_square_star(4)
'''
Output:
****
*  *
*  *
****
'''
