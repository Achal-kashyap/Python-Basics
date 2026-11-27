# 2. Print Even Numbers from 2 to N
# Write a recursive function that accepts a positive integer n and prints all even numbers from 2 up to n.

# Example:

# Input: n = 10
# Output: 2 4 6 8 10

def repeat(n):
    if n<2 :
        return 0 
    print(n, end=" ")
    return repeat(n-2)
print(repeat(10))