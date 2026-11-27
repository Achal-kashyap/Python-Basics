# Write a recursive function that accepts a string and a character. Return a new string with every occurrence 
# of that character removed. Do not use the built-in replace() method.

# Example:
# Input: mississippi, s
# Output: miippi

def function(str,ch):
    if str=="":
        return ""
    if str[0]==ch:
        return function(str[1:],ch)
    return  str[0] + function(str[1:],ch)
print(function("mississippi","s"))