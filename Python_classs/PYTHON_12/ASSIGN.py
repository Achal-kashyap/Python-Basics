#1 Sum

# Algorithm-
#Start
#Read x and y
#Calculate total = x + y
#Print total
#Stop

# IPO-
#Input: x y
#Process: total = x + y
#Output: total

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
total = x + y
print("Sum:", total)


#2: Even or Odd

# IPO:
#Input: x
#Process: Check x % 2 == 0
#Output: "Even" or "Odd"


# Algorithm-
#   1. Start
#   2. Read x
#   3. If x % 2 == 0, print "Even"
#   4. Else, print "Odd"
#   5. Stop

x = int(input("Enter a number: "))
if x % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3:
# IPO:
#   Input: x, y, z
#   Process: Compare x, y, z to find the largest
#   Output: Largest number

# Algorithm-
#   1. Start
#   2. Read x, y, z
#   3. If x >= y and x >= z, print x
#   4. Else if y >= z, print y
#   5. Else, print z
#   6. Stop
        
x = float(input("Enter x: "))
y = float(input("Enter y: "))
z = float(input("Enter z: "))

if x >= y and x >= z:
    print("Largest:", x)
elif y >= z:
    print("Largest:", y)
else:
    print("Largest:", z)


# 4:
# IPO :
#   Input: age
#   Process: Check age >= 18
#   Output: "Eligible" or "Not Eligible"


# Algorithm-
#   1. Start
#   2. Read age
#   3. If age>= 18, print "Eligible"
#   4. Else, print "Not Eligible"
#   5. Stop

age = int(input("Enter age: "))
if age>=18:
    print("Eligible")
else:
    print("Not Eligible")


# 5: 

# IPO 
#   Input: price
#   Process: If price>= 2000, final_price = price - (price * 0.20), else final_price = price
#   Output: final_price


# ALGORITHM:
#   1. Start
#   2. Read price
#   3. If price>= 2000, final_price = price- (price* 0.20)
#   4. Else, final_price = x
#   5. Print final_price
#   6. Stop

price= float(input("Enter price: "))
if x >= 2000:
    final_price = price- (price* 0.20)
else:
    final_price =price
print("Final Price:", final_price)


#  6:

# IPO :
#   Input: x, y, z, avg
#   Process: avg = (x + y + z) / 3, check avg >= 40
#   Output: "Pass" or "Fail"


# Algorothm:
#   1. Start
#   2. Read x, y, z
#   3. avg = (x + y + z) / 3
#   4. If avg >= 40, print "Pass"
#   5. Else, print "Fail"
#   6. Stop

x = float(input("Enter mark 1: "))
y = float(input("Enter mark 2: "))
z = float(input("Enter mark 3: "))

avg = (x + y + z) / 3

if avg >= 40:
    print("Pass")
else:
    print("Fail")
