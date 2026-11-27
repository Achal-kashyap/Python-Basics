# 10. Check Whether a String Is a Palindrome
# Write a recursive function that accepts a string and returns True if it reads the same forward and backward. Otherwise, return False.

# Do not use loops or slicing. The first function call should accept only the word. You may create an inner helper function to compare characters.

# Example:

# Input: "level"
# Output: True

def palindrome(n,s,e):
    if s>=e:
        return True
    if n[s]!=n[e]:
        return False
    return palindrome(n,s+1,e-1)
print(palindrome("level",0,len("aaaa")-1))  
