# 1
def welcome():
    print("Welcome to Python")

welcome()
welcome()
welcome()


# 2
def greet(name):
    print(f"Hello, {name}! Nice to meet you.")

greet("Rahul")


# 3
def show_number(number):
    print(number)

show_number(42)


# 4
def add(a, b):
    return a + b

print(add(5, 7))


# 5
def square(number):
    return number * number

print(square(6))


# 6
def is_even(number):
    return number % 2 == 0

print(is_even(10))
print(is_even(7))


# 7
def get_full_name(first_name, last_name):
    return first_name + " " + last_name

print(get_full_name("Amit", "Shah"))


# 8
def introduce(name, city="Pune"):
    print(f"My name is {name} and I live in {city}.")

introduce("Neha")
introduce("Neha", "Ahmedabad")


# 9
def subtract(a, b):
    return a - b

print(subtract(10, 3))
print(subtract(3, 10))


# 10
def get_min_max(a, b):
    if a < b:
        return a, b
    return b, a

smaller, larger = get_min_max(15, 8)
print(smaller, larger)



# 11
def calculate(a, b):
    return a + b, a - b, a * b, a / b

total, difference, product, quotient = calculate(20, 4)
print(total, difference, product, quotient)


# 12
def count_digits(number):
    if number == 0:
        return 1
    count = 0
    while number > 0:
        number //= 10
        count += 1
    return count

print(count_digits(0))
print(count_digits(12345))


# 13
def classify_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    return "Zero"

print(classify_number(5))
print(classify_number(-3))
print(classify_number(0))


# 14
def calculate_total(price, quantity=1):
    return price * quantity

print(calculate_total(50))
print(calculate_total(50, 4))


# 15
def create_email(username, domain="example.com"):
    return f"{username}@{domain}"

print(create_email("rahul"))
print(create_email("rahul", "gmail.com"))


# 16
def format_name(first, last, uppercase=False):
    full_name = first + " " + last
    if uppercase:
        return full_name.upper()
    return full_name

print(format_name("Amit", "Shah"))
print(format_name("Amit", "Shah", True))


# 17
def percentage(marks, total=100):
    return (marks / total) * 100

print(percentage(450, 500))
print(percentage(85))


# 18
def convert_minutes(minutes, seconds_per_minute=60):
    return minutes * seconds_per_minute

print(convert_minutes(5))
print(convert_minutes(5, 30))


# 19
def student_details(name, age, city):
    print(f"Name: {name}, Age: {age}, City: {city}")

student_details(city="Surat", name="Priya", age=20)


# 20
def bill(item, quantity=1, price=100):
    return f"{item}: Rs. {quantity * price}"

print(bill("Pen"))
print(bill("Notebook", 3, 40))
print(bill("Bag", price=500))
print(bill(item="Pencil", quantity=10, price=5))


