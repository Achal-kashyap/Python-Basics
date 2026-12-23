#1
student = {
    "name": "Dharya",
    "roll_no": 112516,
    "course": "AI/ML",
    "city": "Kalol"
}
print(student.keys())
print(student.values())

#2
countries = dict(
    India = "Delhi",
    BanglaDesh = "Dhaka",
    Pakisthan = "Lahore",
    USA = "Washinton DC",
    Japan = "Tokyo"
)
for key, value in countries.items():
    print(f"The capital of {key} is {value}")

#3
book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
print(book.get("title"))
print(book.get("publisher","Not Available"))
print(book.get("price"))

#4
cart = dict(pen = 10, book = 1, Cold_Drink = 2, Desi = 3)
print(cart)
print(cart.clear())

#5
marks = {
    "Math": 88,
    "Science": 92,
    "English": 85,
    "History": 79,
    "Computer": 96
}
print(f"Total: {sum(marks.values())}")
print(f"Average: {sum(marks.values())/len(marks)}")
print(f"Highest marks: {max(marks.values())}")
print(f"Lowest marks: {min(marks.values())}")

#6
products = {
    "apple": 50,
    "banana": 20,
    "milk": 60,
    "bread": 40
}
product_name = input("Enter product name: ").lower()
print(products.get(product_name, "Product not found"))

#7
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}

name = input("Enter fruit name: ")
if name in fruits.keys():
    print("Fruit is available")
else:
    print("Fruit is not available")

price = int(input("Enter price: "))
if price in fruits.values():
    print("Price is present")
else:
    print("Price is not present")

#8
salaries = {
    "Amit": 55000,
    "Priya": 38000,
    "Rohan": 42000,
    "Neha": 65000,
    "Karan": 32000,
}

count = 0
for emp, salary in salaries.items():
    if salary > 40000:
        print(f"{emp}: ₹{salary}")
        count += 1

print("Count:", count)

#9
numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

even = []
odd = []

for key, value in numbers.items():
    if value % 2 == 0:
        even.append(key)
    else:
        odd.append(key)

print("Even value keys:", even)
print("Odd value keys:", odd)

#10
price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}

total_revenue = 0
for item, unit_price in price.items():
    qty = quantity_sold.get(item, 0)
    revenue = unit_price * qty
    total_revenue += revenue
    print(f"{item}: {revenue}")

print("Total Revenue:", total_revenue)




# Q11
students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}
for name, subjects in students.items():
    print("\nStudent:", name)
    for subject, score in subjects.items():
        print(subject, ":", score)
    total = sum(subjects.values())
    percentage = total / (len(subjects) * 100) * 100
    print("Total:", total)
    print(f"Percentage: {percentage:.2f}%")

# Q12
topper = ""
highest = 0
for name, subjects in students.items():
    total = sum(subjects.values())
    if total > highest:
        highest = total
        topper = name
print("\nTopper:", topper, "with", highest, "marks")

# Q13
stock = {"Soap": 25, "Shampoo": 8, "Toothpaste": 15, "Oil": 4, "Rice": 30}
for product, qty in stock.items():
    if qty < 10:
        print("Low stock:", product, qty)
print("Total stock:", sum(stock.values()))

# Q14
phone_book = {"Aisha": "9876543210", "Rahul": "9123456780", "Meena": "9988776655"}
while True:
    print("\n1. Search  2. Show Names  3. Show All  4. Delete All  5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        name = input("Enter name: ").title()
        print(phone_book.get(name, "Contact not found"))
    elif choice == "2":
        print(list(phone_book.keys()))
    elif choice == "3":
        for name, number in phone_book.items():
            print(name, ":", number)
    elif choice == "4":
        phone_book.clear()
        print("All contacts deleted")
    elif choice == "5":
        break
    else:
        print("Invalid choice")

# Q15
menu = {"Pizza": 250, "Burger": 120, "Pasta": 180, "Dosa": 90, "Coffee": 60}
order = {}
for dish, rate in menu.items():
    print(dish, "₹", rate)
while True:
    dish = input("Enter dish (or 'done'): ").title()
    if dish == "Done":
        break
    if menu.get(dish) is None:
        print("Dish not available")
        continue
    qty = int(input("Enter quantity: "))
    order[dish] = order.get(dish, 0) + qty

grand_total = 0
print("\n----- Bill -----")
for dish, qty in order.items():
    amount = menu.get(dish) * qty
    print(dish, "x", qty, "= ₹", amount)
    grand_total += amount
print("Grand Total: ₹", grand_total)
order.clear()