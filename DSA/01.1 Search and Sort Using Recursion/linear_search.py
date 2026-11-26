# Linear search

'''
I have to write the code of Linear search 

How It Works

1. Start at the very first element of the list.
2. Compare the current element with the value you are looking for.
3. If they match, return the index (position) of the element and stop.
4. If they do not match, move to the next element and repeat until the end of the list is reached.
5. If the element is not found by the end, return a signal indicating it is not present (commonly -1).

Key Characteristics

• No sorting required: Unlike binary search, the data does not need to be sorted beforehand.
• Best-case speed (O(1)): The target is the very first item in the list.
• Worst-case speed (O(n)): The target is the very last item, or not in the list at all, requiring a check of every single element ((n)).


'''

def linear_search(arr, n):
    if len(arr) == 0:
        return f"Array is Empty..!"
    for index in range(len(arr)):
        if arr[index] == n:
            return index
    return -1

arr = [1,2,7,3,7,5,8]
print(linear_search(arr,10))

print("=======================")


def LinearSearch(arr,x,index):
    if len(arr) == index:
        return []
    if arr[index] == x:
        return index
    
    return LinearSearch(arr,x,index+1)


arr = [1,2,7,3,7,5,8]
print(LinearSearch(arr,7,0))


# using recursion

def Linear_searchUsing_Recursion(arr, target, index):
    if(len(arr)==index):
        return -1
    if arr[index] == target:
        return index
    
    return Linear_searchUsing_Recursion(arr, target, index+1)

arr = [1,2,3,5,6,7,8]
print(Linear_searchUsing_Recursion(arr,4,0))

#BooleanRecursion

def bool_linearSearchRecursion(arr, target, index):
    if len(arr) == index:
        return False

    ansFrom_Recursion = bool_linearSearchRecursion(arr, target, index+1)

    # if ansFrom_Recursion == True:
    #     return True
    # if arr[index] == target:
    #     return True
    # return False
    return arr[index] == target or ansFrom_Recursion

arr = [1,2,3,5,6,7,8]
print(bool_linearSearchRecursion(arr,5,0))  



# optimized Code
def bool_linearSearchRecursion_Optimize(arr, target, index):
    if len(arr) == index:
        return False

    if arr[index] == target:
        return True

    return bool_linearSearchRecursion_Optimize(arr, target, index+1)

    # if ansFrom_Recursion == True:
    #     return True
    # if arr[index] == target:
    #     return True
    # return False


    # return arr[index] == target or ansFrom_Recursion

arr = [i for i in range(100000)]
print(bool_linearSearchRecursion_Optimize(arr,500,0)) 