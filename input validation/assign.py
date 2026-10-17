1.
# marks = int(input("Enter marks: "))
# while marks < 0 or marks > 100:
#     print("Invalid marks! Try again.")
#     marks = int(input("Enter marks: "))
# print("Accepted marks:", marks)

2. 
# n = int(input("Enter a positive integer: "))
# while n <= 0:
#     print("Invalid number! Try again.")
#     n = int(input("Enter a positive integer: "))
# print("Accepted number:", n)

3.
# age = int(input("Enter your age: "))
# while age < 0 or age > 120:
#     print("Invalid age! Try again.")
#     age = int(input("Enter your age: "))
# print("Accepted age:", age)

4.
while True:
    print("1. View profile")
    print("2. Edit profile")
    print("3. Settings")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            print("View profile selected")
            break
        case 2:
            print("Edit profile selected")
            break
        case 3:
            print("Settings selected")
            break
        case 4:
            print("Exit selected")
            break
        case _:
            print("Invalid choice! Try again.")

5.

# password = input("Enter password: ")

# while len(password.strip()) < 8:
#     print("Password must contain at least 8 characters.")
#     password = input("Enter password: ")

# print("Password accepted!")

6.

# temp = float(input("Enter temperature: "))

# while temp < -20 or temp > 45:
#     print("Invalid temperature!")
#     temp = float(input("Enter temperature: "))

# print("Accepted temperature:", temp)

7.

# balance = 5000
# amount = int(input("Enter withdrawal amount: "))

# while amount <= 0 or amount > balance:
#     print("Invalid withdrawal amount!")
#     amount = int(input("Enter withdrawal amount: "))

# balance -= amount

# print("Remaining balance:", balance)

8.

# username = input("Enter username: ")

# while len(username) < 5 or " " in username:
#     print("Invalid username!")
#     username = input("Enter username: ")

# print("Accepted username:", username)

9.

# n = int(input("Enter a positive integer: "))

# while n <= 0 or n % 3 != 0 or n % 5 != 0:
#     print("Number must be positive and divisible by 3 and 5.")
#     n = int(input("Enter a positive integer: "))

# print("Accepted number:", n)

10.

# secret_pin = 2468
# attempts = 0
# success = False

# while attempts < 3 and not success:
#     pin = int(input("Enter PIN: "))
#     attempts += 1

#     if pin == secret_pin:
#         success = True
#         print("Access granted!")
#     else:
#         print("Incorrect PIN!")

# if not success:
#     print("Access denied!")


11.

# n = int(input("Enter integer (10-50): "))

# while n < 10 or n > 50:
#     print("Invalid number!")
#     n = int(input("Enter integer (10-50): "))

# if n % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

12.

# balance = 2000
# amount = float(input("Enter deposit amount: "))

# while amount <= 0:
#     print("Deposit must be positive!")
#     amount = float(input("Enter deposit amount: "))

# balance += amount

# print("New balance:", balance)

13.



# n = int(input("Enter integer (1-100): "))

# while n < 1 or n > 100:
#     print("Invalid input!")
#     n = int(input("Enter integer (1-100): "))

# print("Accepted number:", n)


14.

# marks = int(input("Enter marks: "))

# while marks < 0 or marks > 100:
#     print("Invalid marks!")
#     marks = int(input("Enter marks: "))

# if marks >= 75:
#     print("Distinction")
# elif marks >= 60:
#     print("First Class")
# elif marks >= 35:
#     print("Pass")
# else:
#     print("Fail")

15.


# valid = False
# while not valid:
#     username = input("Enter username: ").strip()
#     password = input("Enter password: ")
#     if (len(username) >= 5
#             and " " not in username
#             and len(password) >= 8
#             and password.strip() != ""):
#         valid = True
#         print("Registration successful!")
#     else:
#         print("Invalid username or password. Try again.")

16.
# a = float(input("Enter first number: "))
# op = input("Enter operator (+, -, *, /): ")
# while op not in ["+", "-", "*", "/"]:
#     print("Invalid operator!")
#     op = input("Enter operator (+, -, *, /): ")
# b = float(input("Enter second number: "))
# while op == "/" and b == 0:
#     print("Cannot divide by zero!")
#     b = float(input("Enter second number: "))

# if op == "+":
#     result = a + b
# elif op == "-":
#     result = a - b
# elif op == "*":
#     result = a * b
# else:
#     result = a / b

# print("Result:", result)

17.


# balance = 10000
# choice = 0

# while choice != 4:
#     print("1. Check balance")
#     print("2. Deposit money")
#     print("3. Withdraw money")
#     print("4. Exit")

#     choice = int(input("Enter choice: "))

#     if choice == 1:
#         print("Balance:", balance)

#     elif choice == 2:
#         amount = float(input("Enter deposit amount: "))
#         while amount <= 0:
#             print("Deposit must be positive!")
#             amount = float(input("Enter deposit amount: "))
#         balance += amount
#         print("Updated balance:", balance)

#     elif choice == 3:
#         amount = float(input("Enter withdrawal amount: "))
#         while amount <= 0 or amount > balance:
#             print("Invalid withdrawal!")
#             amount = float(input("Enter withdrawal amount: "))

#         balance -= amount
#         print("Updated balance:", balance)

#     elif choice == 4:
#         print("Thank you!")
#     else:
#         print("Invalid choice!")
#         choice = 0

18.

# month = int(input("Enter month (1-12): "))

# while month < 1 or month > 12:
#     print("Invalid month!")
#     month = int(input("Enter month (1-12): "))

# day = int(input("Enter day (1-31): "))

# while day < 1 or day > 31:
#     print("Invalid day!")
#     day = int(input("Enter day (1-31): "))

# print("Accepted month:", month)
# print("Accepted day:", day)

19.


# quantity = int(input("Enter quantity: "))

# while quantity <= 0:
#     print("Quantity must be positive!")
#     quantity = int(input("Enter quantity: "))

# price = float(input("Enter unit price: "))

# while price <= 0:
#     print("Price must be positive!")
#     price = float(input("Enter unit price: "))

# total = quantity * price

# print("Total cost:", total)

20.

# count = int(input("How many numbers (1-20)? "))

# while count < 1 or count > 20:
#     print("Invalid count!")
#     count = int(input("How many numbers (1-20)? "))

# total = 0
# i = 0

# while i < count:
#     num = float(input("Enter number: "))
#     total += num
#     i += 1

# average = total / count

# print("Average:", average)


21.
# password = input("Enter password: ")

# while (len(password) < 8 or not any(ch.isupper() for ch in password) or not any(ch.islower() for ch in password) or not any(ch.isdigit() for ch in password) or any(ch.isspace() for ch in password)):
#     print("Password must have 8 characters, uppercase, lowercase, digit and no spaces.")
#     password = input("Enter password again: ")

# print("Strong password accepted!")

# 22.
# n = int(input("Enter number (1-10): "))

# while n < 1 or n > 10:
#     print("Invalid number!")
#     n = int(input("Enter number (1-10): "))

# print("Accepted number:", n)

23.
# s1 = int(input("Enter score 1: "))
# while s1 < 0 or s1 > 100:
#     print("Invalid score!")
#     s1 = int(input("Enter score 1: "))

# s2 = int(input("Enter score 2: "))
# while s2 < 0 or s2 > 100:
#     print("Invalid score!")
#     s2 = int(input("Enter score 2: "))

# s3 = int(input("Enter score 3: "))
# while s3 < 0 or s3 > 100:
#     print("Invalid score!")
#     s3 = int(input("Enter score 3: "))

# total = s1 + s2 + s3
# average = total / 3

# print("Total:", total)
# print("Average:", average)

24.
balance = 10000
amount = float(input("Enter withdrawal amount: "))
while amount <= 0 or amount > balance or amount % 100 != 0:
    print("Invalid amount!")
    amount = float(input("Enter withdrawal amount: "))
balance -= amount
print("Withdrawn amount:", amount)
print("Remaining balance:", balance)