'''
By striver
for the outer loop, count the no. of lines
    for the inner loop, focus on the column and count them somewhere to the rows.
        print them inside the inner loop

Observe Symmetry
'''


def solid_square_star(n):
    for i in range(n):
        for j in range(n):
            print("*", end="")
        print()


solid_square_star(4)
'''
Output:
****
****
****
****
'''


def right_triangle_star(n):
    for i in range(n):
        for j in range(i + 1):
            print("*", end="")
        print()


right_triangle_star(4)
'''
Output:
*
**
***
****
'''


def increasing_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()


increasing_number_triangle(4)
'''
Output:
1
12
123
1234
'''


def same_row_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(i, end="")
        print()


same_row_number_triangle(4)
'''
Output:
1
22
333
4444
'''


def inverted_right_triangle_star(n):
    for i in range(1, n + 1):
        for j in range(i - 1, n):
            print("*", end="")
        print()


inverted_right_triangle_star(4)
'''
Output:
****
***
**
*
'''


def inverted_number_triangle(n):
    for i in range(n + 1):
        for j in range(1, n - i + 1):
            print(j, end="")
        print()


inverted_number_triangle(4)
'''
Output:
1234
123
12
1
'''


def star_pyramid(n):
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(2 * i + 1):
            print("*", end="")
        for j in range(n - i - 1):
            print(" ", end="")
        print()


star_pyramid(4)
'''
Output:
   *   
  ***  
 ***** 
*******
'''


def star_pyramid_short(n):
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1) + " " * (n - i - 1))


star_pyramid_short(5)
'''
Output:
    *    
   ***   
  *****  
 ******* 
*********
'''


def inverted_star_pyramid(n):
    for i in range(n):
        for j in range(i):
            print(" ", end="")
        for j in range(2 * (n - i) - 1):
            print("*", end="")
        for j in range(i):
            print(" ", end="")
        print()


inverted_star_pyramid(5)
'''
Output:
*********
 ******* 
  *****  
   ***   
    *    
'''


def full_star_diamond(n):
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for j in range(2 * i + 1):
            print("*", end="")
        for j in range(n - i - 1):
            print(" ", end="")
        print()
    for i in range(n):
        for j in range(i):
            print(" ", end="")
        for j in range(2 * (n - i) - 1):
            print("*", end="")
        for j in range(i):
            print(" ", end="")
        print()


full_star_diamond(4)
'''
Output:
   *   
  ***  
 ***** 
*******
*******
 ***** 
  ***  
   *   
'''


def hourglass_star_pattern(n):
    # upar wala hissa: ulta pyramid
    for i in range(n):
        print(" " * i + "*" * (2 * (n - i) - 1) + " " * i)

    # neeche wala hissa: seedha pyramid
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1) + " " * (n - i - 1))


hourglass_star_pattern(4)
'''
Output:
*******
 ***** 
  ***  
   *   
   *   
  ***  
 ***** 
*******
'''


def half_diamond_star(n):
    for i in range(n):
        for j in range(i + 1):
            print("*", end="")
        print()
    for i in range(1, n + 1):
        for j in range(i - 1, n - 1):
            print("*", end="")
        print()


half_diamond_star(5)
'''
Output:
*
**
***
****
*****
****
***
**
*
'''
