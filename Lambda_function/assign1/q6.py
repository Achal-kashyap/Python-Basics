# 6. Convert Celsius to Fahrenheit
# Create a lambda function that accepts a temperature in Celsius and converts it to Fahrenheit.

# Use this formula:

# Fahrenheit = (Celsius * 9/5) + 32

# Sample value: 25
# Expected output: 77.0

convert= lambda c: (c*9/5)+32
print(convert(25))