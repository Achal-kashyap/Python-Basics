# 5. Find the Product of Digits
# Write a recursive function that accepts a non-negative integer and returns the product of its digits.

# Example:

# Input: 234
# Output: 24

def product(num):
    if num==0:
        return 1
    digit=num%10
    return digit*product(num//10)
print(product(234))