# 7. Check Whether a Number Contains a Digit
# Write a recursive function that accepts a non-negative integer number and a digit target. Return True if the target digit appears in the number. Otherwise, return False.

# Do not convert the number into a string.

# Example:

# Input: number = 4826, target = 8
# Output: True


def find(num,n):
    if n==0:
        return
    digit=num%10
    if digit==n:
        return True
    else:
        return find(num//10,n)
print(find(4826,8))
