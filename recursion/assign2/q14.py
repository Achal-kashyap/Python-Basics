# Write max_digit(n) that returns the largest digit in a non-negative integer.

def max(n):
    if n<10:
        return n
    last =n%10
    remaining=max(n//10)

    if last>remaining:
        return last
    else:
        return remaining
print(max(23456))