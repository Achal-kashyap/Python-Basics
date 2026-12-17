
import json

id = int(input("Enter product id"))
quantity = int(input("Enter new quantity "))

with open("product.json", "r") as file:
    data = json.load(file)

found = False

for product in data:
    if product["id"] == id:
        product["quantity"] = quantity
        found = True
        break

if found:
    with open("product.json", "w") as file:
        json.dump(data, file, indent=4)
else:
    print("Product not found")
