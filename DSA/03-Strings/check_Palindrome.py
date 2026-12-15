#Checking palindrome using Recursion 

def check_palindrome(s):
    
    if len(s) == 0 or len(s) == 1:
        return True
    if(s[0] != s[-1]):
        return False
    
    return check_palindrome(s[1:-1])

s = "nitin"
print(check_palindrome(s))


def check_Palin_Helper(s1,start,end):
    if(start>=end):
        return True
    if s1[0] != s1[end-1]:
        return False

    return check_Palin_Helper(s1,start+1, end-1)

    
def palindrome(s1):
    return check_Palin_Helper(s1,0,len(s1)-1)

s = "nitim"
print(palindrome(s))