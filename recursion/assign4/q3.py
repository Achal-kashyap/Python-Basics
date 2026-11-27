# 3. Find the Sum of Odd Numbers from 1 to N
# Write a recursive function that accepts a positive integer n and returns the sum of all odd numbers from 1 to n.

# Example:

# Input: n = 7
# Output: 16

def sum(n):
    if n<=0:
        return 0
    if n%2==0:
        return n+ sum(n-1)
    return n+ sum(n-2)
print(sum(7))