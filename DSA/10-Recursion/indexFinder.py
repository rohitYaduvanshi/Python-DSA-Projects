# Question is :
'''
               #    Find the First and Last index of the given array
                    But if target value not found return the -1

    TODO #Approach
                    first i will iterate the given array and then 
                    if given target value will match arr[i] to len(arr[i])
                     then it will return the index value
'''

def index_finder(arr,target):
    first_index = -1
    last_index = -1
    if len(arr)==0:
        return -1
    for i in range(len(arr)):
        if arr[i] == target:
            first_index = i
            break
    for i in range(len(arr)-1,-1,-1):
        if arr[i] == target:
            last_index = i
            break


    return [first_index,last_index]

# arr = [3,2,5,2,8,2,1]
arr = []
# arr = [100]
#arr = [7,3,4,2,13,5,3,9,3]
print(index_finder(arr,3))


# Now i have to write the code using Recursion 
'''
TODO
    Step 1:Finding the base case first :
           
  
  '''

def FirstIndexFinder(lst, target):
    if len(lst) == 0:
        return -1
    if lst[0] == target:
        return 0
    

    ans = FirstIndexFinder(lst[1:],target)
    if (ans == -1):
        return -1
    else:
       return ans + 1

def LastIndexFinder(lst,target):
    if len(lst) == 0:
        return -1

    answ = LastIndexFinder(lst[1:],target)
    if answ != -1:
        return answ+1
    if lst[0] == target:
        return 0
    
    return 1




arr = [3,2,5,2,8,2,1]
# arr = []
# arr = [100]
# arr = [7,3,4,2,13,5,3,9,3]

print([FirstIndexFinder(arr,2),LastIndexFinder(arr,2)])


def FirstIndexFinder(lst, target,index):
    if len(lst) == index:
        return -1
    if lst[index] == target:
        return index
    
    return FirstIndexFinder(lst[1:],target)


def LastIndexFinder(lst,target,index):
    if len(lst) == index:
        return -1

    answ = LastIndexFinder(lst[1:],target)
    if answ != -1:
        return answ+1
    if lst[0] == target:
        return 0
    
    return 1
