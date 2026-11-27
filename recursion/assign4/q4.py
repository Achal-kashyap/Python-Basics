# 4. Count How Many Times a Digit Appears
# Write a recursive function that accepts a non-negative integer number and a digit target. Return how many times the target digit appears in the number.

# Do not convert the number into a string.

# Example:

# Input: number = 52525, target = 5
# Output: 3

def found(num,n):
    if num==0:
        return 0
    digit=num%10
    if n==digit:
        return 1+found(num//10,n)
    return found(num//10,n)
print(found(52525,5))