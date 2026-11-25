# Write factorial(n) that returns n!.

def factorial(n):
    if n==0:
        return 
    return n*factorial(n-1)
print(factorial(5))