# Write a recursive function that accepts a message and a positive integer n. Print the message exactly n times.

# Example:

# Input: message = "Hello", n = 3
# Output:
# Hello
# Hello
# Hello

def message(msg,n):
    if n==0:
        return ""
    print(msg)
    return message(msg ,n-1)
print(message("hello",3))