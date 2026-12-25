# Checking array is sorted or not

'''
TODO Check if an Array is Sorted

Given an array arr[], check if it is sorted in ascending order or not. Equal values are allowed in an array and two consecutive equal values are considered sorted.

Examples: 

Input: arr[] = [10, 20, 30, 40, 50]
Output: true
Explanation: The given array is sorted.

Input: arr[] = [90, 80, 100, 70, 40, 30]
Output: false
Explanation: The given array is not sorted.

'''

# Brute Force Approach 
# iterate the array completely and compare the current element is smaller than next element or not 

def check_ArraySorted_orNOt(arr):
    if len(arr) == 0 or len(arr) == 1:
        return True
    for i in range(len(arr)-1):
        if arr[i]>arr[i+1]:
            return False
    return True
        