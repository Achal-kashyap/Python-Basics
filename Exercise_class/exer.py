# num = 0
# while num>=-10:
#     name="achal" 
#     print(num)
#     num-=1   
# print(name)

# message = "global"
# def outer():
#     message = "enclosing"
#     def inner():
#         print(message)
#         print(len("cat"))
#     inner()
# outer()


# msg="helo"
# def outer():
#     msg="hii"
#     def inner():
#         nonlocal msg
#         msg=msg+" guys"
#     inner()  
# outer()
# print(msg)

# def outer():
#     age=20
#     print(age)
#     return age
# data=outer()
# print(data)

# life of age is just inside the function after that the value 20 assign to the new variable data

# def make_counter():
#     count=0
#     def increment():
#         nonlocal count
#         count+=1 
#         return count
#     return increment
# counter=make_counter()
# print(counter())
# print(make_counter()())
# print(counter())
# print(make_counter())

# def function(n):
#     if n=="":
#         return ""
#     if n[0]==n[-1]:
#         print("palindrone")
#     else:
#         print("not a palindrone")
#     return function(n[1:len(n)-2])
# print(function("asdfghjkl"))

# count = 0
# def function(n,count):
#     if n == count:
#         return
#     count += 1
#     print(count)
#     function(n,count)
# function(5,count)

# check = lambda a: "positive" if a>0 else "negative" if a<0 else "zero"
# print(check(0))

# add= lambda a,b: a+b
# print(add(4,5))


# words = ["apple", "kiwi", "banana", "fig"]
# result = sorted(words, key=lambda word: len(word))
# print(result)



# words = ["apple", "kiwi", "banana", "fig"]
# result = sorted(words,key=lambda word: len(word),reverse=True)
# print(result)

# word = "python"
# result = map(lambda ch: ch.upper(), word)
# print("".join(result))

# word = "education"
# result = filter(lambda ch: ch in "aeiou", word)
# print("".join(result))


# mul= lambda a,b:a*b
# print(mul(4,5))

# import math

# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.pi)
# import random
# list=["jerry","tom", "darshit"]
# print(random.choice(list))
# import datetime
# current_time = datetime.datetime.now()
# print(current_time)

# import datetime
# today = datetime.datetime.now()
# print(today.month)


# import calendar
# print(calendar.month(2026, 11))

numbers = [10, 40, 30, 40]
# numbers.append(50)
# print(numbers)
# numbers.insert(0,5)
# print(numbers)
# numbers.remove(10)
# print(numbers)
# l=numbers.pop()
# print(numbers)
# print(l)
# numbers.extend([50,60])
# print(numbers)
# del numbers[1:3]
# print(numbers)
# numbers.clear()
# print(numbers) 
# numbers.reverse()
# print(numbers)
# print(numbers.count(40))
# print(numbers)
# numbers.sort()
# print(numbers)
# print(numbers.index(10))

# print(40 in numbers)
# print(10 not in numbers)
# print(len(numbers))

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
