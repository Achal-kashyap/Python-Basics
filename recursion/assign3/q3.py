# 3. Check Whether a String Is a Palindrome
# Write a recursive function that accepts a string and returns whether it reads the same forward and backward. The function must compare characters recursively without using loops or slicing.

# Example:
# Input: level
# Output: True


def palindrome(n,s,e):
    if s>=e:
        return True
    if n[s]!=n[e]:
        return False
    return palindrome(n,s+1,e-1)
print(palindrome("1111",0,len("aaaa")-1))