# Write a recursive function that accepts a positive integer and returns the sum of the digits at even
#  positions, counting positions from the rightmost digit as position 1.

# Example:
# Input: 583246
# Output: 12
# (The digits at even positions from the right are 4, 2, and 8.)

def even_sum(n,p=1):
    if n==0:
        return 0
    digit=n%10
    if p%2==0:
        return digit+even_sum(n//10,p+1)
    return even_sum(n//10,p+1)
print(even_sum(794613))