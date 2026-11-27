# Write a recursive function that accepts a string and returns the number of characters in it.

# Do not use len(), loops, or slicing.

# Example:

# Input: "coding"
# Output: 9

def count_char(s):
    if s == "":
        return 0

    return 1 + count_char(s[1:])
print(count_char("coding"))