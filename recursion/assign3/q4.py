# Write a recursive function that accepts a string and a character. Return how many times that character appears in the string. Treat uppercase and lowercase characters as different.

# Example:
# Input: programming, m
# Output: 2


def function(word,ch):
    if len(word)==0:
        return 0
    count=0
    if ch==word[0]:
        return 1+ function(word[1:],ch)
    return function(word[1:],ch)
print(function("programming","m"))