# Write a recursive function that accepts two positive integers and returns their greatest common divisor (GCD). Do not use built-in GCD functions.

# Example:
# Input: 48, 18
# Output: 6

def hcf(x,y):
    if y==0:
        return x
    return hcf(y,x%y)
print(hcf(48,18))