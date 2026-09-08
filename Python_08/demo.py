
a=int(input("Enter a number: "))
if a>10:
    print("greater then 10")

a=int(input("Enter age: "))
if a>18:
    print("Adult")

a=int(input("Enter a number : "))
if a>0:
    print("positive")

marks=int(input("enter a number :"))
if marks>=40:
    print("pass")

a=int(input("Enter a number : "))
if a==0:
    print(0)

a=int(input("Enter a number : "))
if a>0:
    print("Positive")
else:
    print("not positive")

age=int(input("Enter a number : "))
if age>=18:
    print("Adult")
else:
    print("minor")

numbers=int(input("Enter a number"))
if numbers%2==0:
    print("Even")
else:
    print("Odd")

marks=int(input("Enter marks : "))
if marks>=40:
    print("pass")
else:
    print("fail")
 
a=int(input("Enter a number : "))
b=int(input("Enter a number : "))
if a>b:
    print(f"{a} is greater")
else:
    print(f"{b} is greater")

marks=int(input("enter your number..."))
if marks>=90:
    print("A")
elif marks>=80:
    print("B")
elif marks>=60:
    print("C")
else:
    print("Fail")


number=int(input("Enter your number..."))
if number<0:
    print("negative")
elif number>0:
    print("Positive")
elif number==0:
    print("number is zero")
else:
    ("please enter a valid number...")

# Q11 - Grade Calculator
marks = int(input("Enter marks: "))

if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("F")


# Q13 - Day Number
day = int(input("Enter day number: "))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
else:
    print("Other")


# Q14 - Student Result
marks = int(input("Enter marks: "))

if marks >= 75:
    print("Excellent")
elif marks >= 60:
    print("Good")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")


# Q15 - Number 1, 2, 3 or Other
num = int(input("Enter a number: "))

if num == 1:
    print("1")
elif num == 2:
    print("2")
elif num == 3:
    print("3")
else:
    print("Other")


# Q16 - Age Between 18 and 60
age = int(input("Enter age: "))

if age >= 18:
    if age <= 60:
        print("Between 18 and 60")


# Q17 - Marks
marks = int(input("Enter marks: "))

if marks >= 40:
    if marks >= 75:
        print("Good")
    else:
        print("Passed")
else:
    print("Failed")


# Q18 - Positive and Greater Than 100
num = int(input("Enter a number: "))

if num > 0:
    if num > 100:
        print("Greater than 100")


# Q19 - Age Check
age = int(input("Enter age: "))

if age >= 18:
    if age >= 60:
        print("Senior citizen")
    else:
        print("Adult")
else:
    print("Minor")


# Q20 - Non-zero, Positive or Negative
num = int(input("Enter a number: "))

if num != 0:
    if num > 0:
        print("Positive")
    else:
        print("Negative")
else:
    print("Zero")


# Q21 - Age and Marks
age = int(input("Enter age: "))
marks = int(input("Enter marks: "))

if age >= 18 and marks >= 40:
    print("Eligible")


# Q22 - Special Number
num = int(input("Enter a number: "))

if num < 10 or num > 100:
    print("Special")


# Q23 - Age and ID
age = int(input("Enter age: "))
has_id = True

if age >= 18 and has_id:
    print("Allowed")


# Q24 - Both Numbers Greater Than 10
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > 10 and num2 > 10:
    print("Both are greater than 10")


# Q25 - Less Than 0 OR Greater Than 100
num = int(input("Enter a number: "))

if num < 0 or num > 100:
    print("Number is outside the range")


# Q26 - Using NOT
is_closed = False

if not is_closed:
    print("Open")


# Q27 - Between 10 and 50
num = int(input("Enter a number: "))

if num >= 10 and num <= 50:
    print("Between 10 and 50")


# Q28 - Outside 10 to 50
num = int(input("Enter a number: "))

if num < 10 or num > 50:
    print("Outside the range")


# Q29 - Student, ID and Ticket
is_student = True
has_id = True
has_ticket = True

if is_student and has_id and has_ticket:
    print("Allowed")


# Q30 - Eligibility Checker
age = int(input("Enter age: "))
marks = int(input("Enter marks: "))
has_id = input("Do you have ID? (yes/no): ")

if age >= 18 and marks >= 40 and has_id == "yes":
    print("Eligible")
else:
    print("Not eligible")