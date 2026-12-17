# Check if array is sorted 

'''

# Approach
suppose there is an array [1,2,3,4,5] and [30,5l,2,6,1,8]
now i have to write the code of sorted array 
   define the function sortedArray_Fineder(arr):
        i'll itereate the array element first 
         and then
                check the condition that "the first item of the array is smaller and equal to the next item of an array 
                    if it is True the return 
                otherwise 
                    return False
'''

def sortedArray_finder(lst):
    if len(lst) <=1:
        return True
    for i in range(len(lst)-1):
        if lst[i] == 0:
            return False
        if lst[i] > lst[i+1]:
            return False
    return True


'''
# Approach Using Recursion
step 1: finding the base case -->> 
'''
def sortArrayFinder(lst):
    if len(lst)==0 or len(lst)==1:
        return True
    if lst[0]<lst[1]:
        return sortArrayFinder(lst[1:])
    else:
        return False
    
def sortArrayFinder3(lst):
    if len(lst)==0 or len(lst)==1:
        return True
    if lst[0]>=lst[1]:
        return False

    return sortArrayFinder3(lst[1:])





# arr = [44,9,3,4,5,6]
#arr=[]
# arr =[1]
arr = [1,2,3,4,0,6,99,6]
# arr = [1,1,2,2,5]
#arr = [1,2,3,4,5,6]
#print(sortedArray_finder(arr))
print(sortArrayFinder(arr))
# print(arr[1:])