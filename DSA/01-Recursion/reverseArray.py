# Reversing an array using recursion 

def reverseArray_UsingRecursion(arr):
    
    if len(arr)<=0:
        return []
    
    smallAns = reverseArray_UsingRecursion(arr[1:])
    return  smallAns + [arr[0]]

arr = [1,2,3,5,6,7,8,4]
print(reverseArray_UsingRecursion(arr))  


def revAlgo(arr,s,e):
    if (s>=e):
        return
    arr[s],arr[e] = arr[e], arr[s]
    revAlgo(arr, s+1,e-1)

arr = [1,2,3,5,6,7,8,4]
revAlgo(arr,0,len(arr)-1)
print(arr)
