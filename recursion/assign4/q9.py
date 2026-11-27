# 9. Count Vowels in a String
# Write a recursive function that accepts a string and returns the total number of vowels (a, e, i, o, u).

# Assume the input contains lowercase English letters only.
# Do not use loops or slicing.

# Example:

# Input: "education"
# Output: 5


def vowel(str):
    if str=="":
        return 0
    if str[0] in "aeiou":
        return 1+vowel(str[1:])
    return vowel(str[1:])
print(vowel("education"))
