# Removing character using Recursion
def remove_char(s, ch):
    if len(s) == 0 or len(s) == "":
        return s

    smallAns = remove_char(s[1:], ch)
    if s[0] == ch:
        return smallAns
    else:
        return s[0]+smallAns
    



s = "zRohitzzzrohitz"
print(remove_char(s,'z'))