# 6. Find the First Digit of a Number
# Write a recursive function that accepts a non-negative integer and returns its first (leftmost) digit.

# Do not convert the number into a string.

# Example:

# Input: 5837
# Output: 5

def found(num):
    if num<10:
        return num
    return found(num//10)
print(found(5887))

