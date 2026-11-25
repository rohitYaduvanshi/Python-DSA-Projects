# Approach
'''
I have to write the code of "Sum of array"
we have to return the total sum of an array->
   suppose arr = [1,2,4,5,2,6] total_sum of this array will be = 20
   
       firstly Define the function sum_Of_Array(lst):
            Taking the countainer to store the total_sum
            suppose arr = [1,2,4,5,2,6]
               total_sum = 0
               for i in range(len(lst)):
                   total_sum += lst[i]
                return total_sum
                    
'''

def sum_Of_Array(lst):
    total_sum = 0
    for i in range(len(lst)):
        total_sum += lst[i]
    return total_sum

arr = [1,2,4,5,2,6,76,4,23,6,4,2,5,6,29,6,4]
print(sum_Of_Array(arr))


# Recursion approach
'''
So now i have to write the code {algo} using the recursion
Step 1:  Finding the base case first --<<  when array's length will be one or less the 
         we return the array current item as total_sum

  
'''


def totalSum_array(arr):
    total_sum = 0
    if len(arr)==0 or len(arr) == 1:
        total_sum += arr[0]
    if len(arr) > 1:
        ans = totalSum_array(arr[1:])
        total_sum = arr[0] + ans
    return total_sum

lst = [1,2,3,4]
print(totalSum_array(lst))


# Using Tail recursion

def sum_array_Tail(arr, accumulator = 0):
    if len(arr)==0:
        return accumulator
    accumulator += arr[0]

    return sum_array_Tail(arr[1:], accumulator)

lst = [1,2,3,4]
print(sum_array_Tail(lst))

