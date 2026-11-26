# Write a recursive function that accepts a positive integer and repeatedly adds its digits until only one digit remains.
#  Return that final digit.

# Example:
# Input: 9875
# Output: 2
# (First: 9 + 8 + 7 + 5 = 29; then: 2 + 9 = 11; then: 1 + 1 = 2.)


def sum(n):
    if n==0:
        return 0
    digit =n%10
    return digit +sum(n//10)

def onedigit(n):
    if n<10:
        return n
    return onedigit(sum(n))
print(onedigit(782164656))
