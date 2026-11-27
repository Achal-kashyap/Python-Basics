# 4. Check Even or Odd
# Create a lambda function that accepts a number and returns "Even" if the number is even, otherwise returns "Odd".

# Sample value: 7
# Expected output: "Odd"

check= lambda a: "even" if a%2==0 else "odd"
print(check(7))