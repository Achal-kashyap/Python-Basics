# Write a recursive function that accepts a positive integer and returns the number with its digits in reverse order. Do not convert the number into a string.

# Example:
# Input: 4827
# Output: 7284



def reverse(n,rev=0):
    if n==0:
        return rev
    digit=n%10
    rev=rev*10+digit
    return reverse(n//10,rev)
print(reverse(12345678))