# Merge Sort

'''
#Approach Designing
   suppose there is an arr = [3,4,7,5,10,2,8,9]
   Now we have to divide it into two parts using this formula {mid = start+(end - start)//2}

'''

def mergeSort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2
    left = mergeSort(arr[:mid])
    right = mergeSort(arr[mid:])

    return merge(left,right)

def merge(left, right):
    merged = []
    i=j=0

    while i< len(left) and j<len(right):
        if left[i]<=right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1 
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

    
arr = [5,2,7,6,2,2,1,9]
arr = [30,4,7,50,10,2,8,9, 1, 0, 11, 121, 1300, 14, 150]
print(mergeSort(arr))


