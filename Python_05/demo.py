# a="PYTHON"
# print(a[0])
# print(a[-2])
# print(len(a))
# print(a[::-1])

# first_name="Achal"
# last_name="Kashayp"
# print(first_name+" "+last_name)

# a1="python"
# a2=a1
# a2=a1[1:]
# print(a[::-1])
# print(len(a))
# print(a[0])

# b1="achal"
# print(b1.upper())
# print(b1[0:2]+"a"+b1[3:6])

# print(b1.capitalize())
# b2="ACHAL"
# print(b1.lower())
# b3="acHAl"
# print(b3.swapcase())
# b4="python programming"
# print(b4.title())

# b5="HellO"
# print(b5.casefold())

# print("k" not in b5)
# print(b5.find("O"))
# print(b5.find("H"))
# print(b5.index("O"))

# b6="assaaaaaa"
# print(b6.count("a"))

# print(b4.startswith("python"))
# print(b4.endswith("ing"))

# b7=input("Enter your text...")
# print(b7.swapcase())
# print(b7.capitalize())
# print(b7.title())
# print(b7.count("p"))
# print(b7.lower())
# print(b7.endswith("programing"))

# b8="kashyap"
# print(b8.replace("kashyap", "Achal"))

# new="python programing"
# new1=new.startswith("Py")

# a=input()
# print(type(int(a)))

# first ,last=input("Enter your first and last name:").split()[:2]
# print(first)
# print(last)
# print(f"your first name is {first} and your last name is {last}")
# num=34.5954562452
# print(f"your number is {num:.2f}")
# num2=34.5954562452
# print(f"addition of {num} and {num2} is {num+num2}")
# print(num,num2,sep="-")
 
# date, month, year=int(input("Enter your date, month and year:").split())
# print(f"your date is {date} and month is {month} and year is {year}")
# dob = input("Enter your DOB (DD/MM/YYYY): ")

# day, month, year = dob.split("/")

# print(f"Day: {day}", end=" ")
# print(f"Month: {month}", end=" ")
# print(f"Year: {year}")
# print(f"Your DOB is {day}-{month}-{year}")
# num=int(input("Enter your number: "))
# if num%2==0:
#     print("even")
# else:
#     print("odd")
# i=int(input("Enter your number: "))
for i in range(1, 11):
    if i%2==0:
        print(i*2)

for i in range(1, 11):
    if i%2!=0:
        print(i*3)
