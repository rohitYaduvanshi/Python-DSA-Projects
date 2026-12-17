# Return_subsequences_of_a_string

def Return_subsequences_of_a_string(s):
    # base case
    if s == '':
        ans = ['']
        return ans
    smallAns = Return_subsequences_of_a_string(s[1:])
    mychar = s[0]
    ans = []
    ans.extend(smallAns)  # ans = [b, c, bc, '']

    for eachPermutation in smallAns:
        ans.append(mychar+eachPermutation)
    return ans



s = "abc"
print(Return_subsequences_of_a_string(s))