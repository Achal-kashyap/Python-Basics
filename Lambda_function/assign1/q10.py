# 10. Calculate the Final Price
# Create a lambda function that accepts the original price and discount percentage. Return the final price after applying the discount.

# Formula:

# Final Price = Original Price - (Original Price * Discount / 100)

# Sample values: Original price = 1000, Discount = 10
# Expected output: 900.0

final=lambda ori, dis: ori -(ori*dis/100)
print(final(1000,10))