# permutation_of_String

def permutation_of_String(s):
    if s == '':
        return ['']
    
    currentChar = s[0]
    permutation_of_Small_String = permutation_of_String(s[1:])
    all_Permutation = []

    for eachPerm in permutation_of_Small_String:
        for position in range(0,len(eachPerm)+1):
            all_Permutation.append(eachPerm[0: position]+currentChar+ eachPerm[position:])
    return all_Permutation

ans = permutation_of_String('abc')
print(ans)