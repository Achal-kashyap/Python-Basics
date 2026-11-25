# num=input("enter a number")
# count=0
# sum=0
# for ch in num:
#     count+=1
#     sum+=int(ch)
# print(count,sum)


# 2....
# str=input("enter a string")
# for i in str:
#     if str.count(i)==1:
#         print(i)


#3....

# for i in range(6):
#     for j in range(1,i):
#         print(j,end=" ")
#     print()

# 4..........

def info():
    city = "Pune"
    print(city)

info()

5

school = "School"

def scl():
    print(school)

scl()

6

if True:
    score = 5

print(score)


7
if True:
    score = 5

print(score)

8
school = "School"

def scl():
    print(school)

scl()

9
for score in range(6):
    pass

print(score)

10
clicks = 0
def click():
    global clicks
    clicks += 1
click()
print(clicks)

11
lis = [1,2,3,4]

def li():
    return lis

l = li().append(30)
print(l)

12
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment
counter = make_counter()
print(counter())
print(counter())
print(counter())

13
x = 1
def outer():
    x = 2         
    def inner():             
        x = 3             
        print(x)         
    inner()         
    print(x)     
outer()     
print(x)

# 3
# 2
# 1

14
def outer_function(x):
    def inner_function(y):
        return x + y
    return inner_function
function = outer_function(5)
print(function(4))

15
# Explain why variable names such as list, str, and sum should usually be avoided.

# Variable names like "list", "str", and "sum" are usually avoided because they are built-in functions they act as functions

