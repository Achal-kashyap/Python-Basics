# 6. Check Whether a Number Is a Prime Number
# Write a recursive function that accepts an integer greater than 1 and checks whether it is prime. Use recursion to test possible divisors. Do not use loops.

# Example:
# Input: 29
# Output: True

def prime(n,i=2):
    if n==i:
        return True
    if n%i==0:
        return False
    return prime(n,i+1)
print(prime(29))