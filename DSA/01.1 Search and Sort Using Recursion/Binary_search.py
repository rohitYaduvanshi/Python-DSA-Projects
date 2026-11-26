'''
Binary search is an efficient algorithm for finding a specific target value within a sorted list or array.
Instead of checking every item one by one from the beginning, it repeatedly divides the search area in half until the target is found or the remaining area is empty.

How It Works

To use binary search, your list must be sorted (e.g., lowest to highest, or A to Z).
1. Find the middle: Look at the element right in the middle of the list.
2. Compare: Check if this middle element matches your target value.
3. Eliminate half:
	• If it matches, you're done.
	• If your target is smaller than the middle element, ignore the right half of the list.
	• If your target is larger, ignore the left half of the list.
4. Repeat: Take the remaining half, find its new middle, and repeat the process until you find the target or run out of items.

Real-World Example

Imagine looking up a word in a physical dictionary, or playing a "guess the number between 1 and 100" game:
• You guess 50 (the middle). The person says "higher."
• You now know the number isn't 1 through 50, eliminating 50 numbers in a single guess.
• Next, you guess 75 (the middle of 51–100). The person says "lower."
• You continue halving the possibilities, guaranteeing you will find any number between 1 and 100 in at most 7 guesses.

Why It Is Useful

• Extreme Speed: In a list of 1 million items, a standard step-by-step search (linear search) could take up to 1,000,000 checks. Binary search will find the item in at most 20 checks.
• Time Complexity: Developers describe its speed as (O(log n)) (logarithmic time), meaning as the list doubles in size, it only takes one extra step to search it.

Key Limitation

The data must be sorted beforehand. If your list is scrambled, binary search will not work—you either have to sort the list first or use a simpler method like linear search.
If you'd like to explore this further, let me know:
• Your preferred programming language (Python, Java, C++, JavaScript, etc.) to see a working code example
• Whether you want to compare it against linear search or hash tables

'''


# unsorted array 
def array_sortingFirst(arr):
    
    # firstly sorting the array
    while True:
        changed = False

        for i in range(len(arr)-1):
            if arr[i] > arr[i+1]:
                arr[i],arr[i+1] = arr[i+1], arr[i]
                changed = True
        if not changed:
            return arr






# Secondly implementing the binary search 
def binary_Search(arr,target):
    left,right = 0, len(arr)-1

    while(left<=right):
        mid = (left+right)//2

        if arr[mid] == target:
            return mid
        elif arr[left] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
            

   
arr = [3,2,6,9,8,1]

print("========= Unsort to sorted ======")
sortArray = array_sortingFirst(arr)
print(sortArray)

print("========= Searching from sorted ======")
search_value = binary_Search(sortArray, 9)
print(search_value) 

print("======== Recursion ========")

# Using recursions Implementing the binary search

def Binary_Search_Helper(arr, target,left, right):
    if (left>right):
        return False
    # Finding Mid value 
    mid = (left+right)//2

    #now Camparing with given target 
    if (arr[mid] == target):
        return True
    if (arr[mid] > target):
        return Binary_Search_Helper(arr, target,left,mid-1)
    return Binary_Search_Helper(arr,target,mid+1,right)


def BinarySearch(arr, target):
    return Binary_Search_Helper(arr,target,0,len(arr)-1)

arr = [1,2,3,4,5,6]
# arr = []

BinarySearch_output = BinarySearch(arr, 5)
print(BinarySearch_output)