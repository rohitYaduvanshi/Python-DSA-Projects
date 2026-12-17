# Question
# Write a program to find all the index of a given array.
'''
# Approach
   Suppose there is given array     ``arr = [1,2,4,2,5,8,2,7]``
   --> now if target value will be = 2 then output comes like this      ``[1,3,6]``
   TODO 
       1> Print the indexes
       2> Update the answer in the list provided
       3> Update indices in the global list
       4> Return answer as a new_lst
 '''
def all_IndexFinder(arr, target):
    new_arr = []
    for i in range(len(arr)):
        if arr[i] == target:
            new_arr.append(i)
    return new_arr

arr = [1,2,4,2,5,8,2,7]
print(all_IndexFinder(arr,2))


# Now Write the code with Recursion algorithm
def allIndex_Finder(arr, target):
    new_lst = []
    if len(arr) == 0:
        return []
    if arr[0] == target:
        new_lst.append(0)
    reset = allIndex_Finder(arr[1:],target)
    for i in reset:
        new_lst.append(i+1)
    return new_lst

arr = [1,2,4,2,5,8,2,7]
print(allIndex_Finder(arr,2))


# 3rd way
def IndexFinder(arr, target, index):
    if len(arr) == index:
        return 
    if arr[index] == target:
        print(index)
    
    return IndexFinder(arr,2,index+1)

arr = [1,2,4,2,5,8,2,7]
IndexFinder(arr,2,0)


# Now 
'''
2> Update the answer in the list provided
I have to write the code of this
'''

def Updating_Answer_inList(arr, target, index,Updated_list):
    if len(arr) == index:
        return 
    if arr[index] == target:
        Updated_list.append(index)
    Updating_Answer_inList(arr, target, index+1,Updated_list)

    return Updated_list
    
Updated_list = []
arr = [1,2,4,2,5,6,2,8,2,0]
print(Updating_Answer_inList(arr,2,0,Updated_list))


# Update Indices in the global list
'''

'''