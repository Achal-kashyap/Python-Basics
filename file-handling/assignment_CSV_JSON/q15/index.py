import json
import csv
with open("products.json", "r") as file:
    products = json.load(file)

sales = {}

with open("sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        pid = row["product_id"]
        quantity = int(row["quantity"])

        if pid not in sales:
            sales[pid] = 0

        sales[pid] += quantity

report = {}
total_revenue = 0

for pid, quantity in sales.items():
    name = products[pid]["name"]
    price = products[pid]["price"]

    revenue = quantity * price

    report[pid] = {
        "name": name,
        "quantity_sold": quantity,
        "revenue": revenue
    }

    total_revenue += revenue

result = {
    "products": report,
    "total_revenue": total_revenue
}

with open("sales_report.json", "w") as file:
    json.dump(result, file, indent=4)

print("Sales report generated successfully!")