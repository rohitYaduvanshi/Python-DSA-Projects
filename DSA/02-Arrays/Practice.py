

# Write a function to implement the pushZerotoEnd 

def pushZerotoEnd(arr):
    k = 0
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[k] = arr[i]
            k += 1
    while k < len(arr):
        arr[k] = 0
        k += 1

# Working of the above function is as follows:
# Suppose we have an array arr = [0, 1, 2, 0, 3, 0, 4, 5]
# The function will iterate through the array and move all non-zero elements to the front of the array, while keeping track
#  of the index k where the next non-zero element should be placed. After all non-zero elements have been moved, 
# the remaining positions in the array will be filled with zeros.


def pushZerotoEnd_again(arr):
    k = 0
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[k], arr[i] = arr[i], arr[k]  # Swap elements however, this will not work as expected because it will swap the elements even if they are the same, which is unnecessary.
            k += 1

# Working of the above function (Swapping is) as follows:
# Suppose we have an array arr = [0, 1, 2, 0, 3, 0, 4, 5]


def rotateArr(arr,d):
    n = len(arr)
    d = d%n # In case d is greater than n, we take the modulo to get the effective number of rotations needed.
    # complexity of this function is O(n) because we are iterating through the array three times (once for each reversal), and the space complexity is 
    #   O(1) because we are not using any extra space that scales with the input size.
    arr[:] = arr[d:] + arr[:d]


# without slicing and using single for loops, we can use the reverse method to rotate the array in place. 
# The idea is to reverse the first d elements, then reverse the remaining n-d elements, and finally
#  reverse the entire array. This will effectively rotate the array to the left by d positions.

def rotateArr(arr,d):
    n = len(arr)
    for i in range(n):
        if i <d:
            arr[i] = arr[i+d]
        
        

arr = [1, 2, 3, 4, 5, 6, 7]
d = 2
print(rotateArr(arr,d))




# Rotate an array by d elements in o(n) time and 0(1) space complexity.

