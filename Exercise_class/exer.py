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

# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]
# for stu in marks:
#     total = 0
#     for m in stu:
#         total+= m
#     avg = total//len(stu)
#     print("Average:", avg,"%")


# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]

# for j in range(3):
#     total = 0
#     for i in range(3):
#         total += marks[i][j]
#     avg = total/3
#     print("Subject", j+1, "Average:", avg)


# matrix = [
#     [1, 2, 3],
#     [4,5, 6],
#     [7,8,9]
# ]
# for i in range(3):
#     for j in range(3):
#         print(matrix[j][i], end=" ")
#     print()



# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# result = []
# for i in range(3):
#     row = []
#     for j in range(3):
#         row.append(matrix[j][i])
#     result.append(row)
# for i in result:
#     print(i)


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for j in range(3):
#     for i in range(3):
#         if i % 2 == 0:
#             print(matrix[j][i], end=" ")
#         else:
#             print(matrix[2-j][i], end=" ")
#     print() 


 
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9] 
# ]

# for i in range(3):
#     if i % 2 == 0:
#         for j in range(3):
#             print(matrix[i][j],end="")
#     else:
#         for j in range(2, -1, -1):
#             print(matrix[i][j],end="")
#     print()

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for i in range(3):
#     print(matrix[0][i], end=" ")
# for i in range(1, 3):
#     print(matrix[i][2], end=" ")
# for i in range(1, -1, -1):
#     print(matrix[2][i], end=" ")
# print(matrix[1][0], end=" ")
# print(matrix[1][1])


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# top = 0
# bottom = 2
# left = 0
# right = 2

# while top <= bottom and left <= right:
#     for i in range(left, right + 1):
#         print(matrix[top][i], end=" ")
#     top += 1
#     for i in range(top, bottom + 1):
#         print(matrix[i][right], end=" ")
#     right -= 1
#     if top <= bottom:
#         for i in range(right, left - 1, -1):
#             print(matrix[bottom][i], end=" ")
#         bottom -= 1
#     if left <= right:
#         for i in range(bottom, top - 1, -1):
#             print(matrix[i][left], end=" ")
#         left += 1

# def roman(s):
#     values={
#         "I":1,
#         "V":5,
#         "X":10,
#         "L": 50,
#         "C":100,
#         "D":500,
#         "M":1000
#     }

#     total=0
#     for i in range(len(s)):
#         if i+1<len(s) and values[s[i]]<values[s[i+1]]:
#             total-= values[s[i]]
#         else:
#             total+=values[s[i]] 
#     return total

# print(roman("MCCCC"))




# 14. Longest Common Prefix
# Easy
# Topics
# premium lock icon
# Companies
# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".

 

# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:

# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.
 

# Constraints:

# 1 <= strs.length <= 200
# 0 <= strs[i].length <= 200
# strs[i] consists of only lowercase English letters if it is non-empty.
 
# Seen this question in a real interview before?
# 1/6
# Yes
# No

# str=["flower",
#      "flow",
#      "flight"]
# ans=""
# for j in range(min(len(s) for s in str)):
#     for i in range(0,len(str)):
#         if str[0][j]!=str[i][j]:
#             break
#     else:
#         ans+=str[0][j]
# print(ans)




# str=["flower",
#      "flow",
#      "flight"]

# ans=""
# for i in range(min(len(s) for s in str)):
#     for j in range(1,len(str)):
#         if str[0][i]!=str[j][i]:
#             break
#     else:
#         ans+=str[0][i]
# print(ans)


# str=["flower",
#      "flow",
#      "flight"]
# def longestCommonPrefix(str):
#     ans=""
#     for i in range(min(len(s) for s in str)):
#         for j in range(1,len(str)):
#             if str[0][i]!=str[j][i]:
#                 break
#         else:
#             ans+=str[0][i]
#     return ans
# print(longestCommonPrefix(str))

# colors = {"red", "blue", "green"}
# # colors.clear()
# print(colors)
# if not colors:
#     print("empty string")
# if len(colors)==0:
#     print("empty")
# if colors==set():
#     print("empty")

# print("red" in colors)
# A = {1, 2, 3, 4}
# B = {3, 4, 5}
# print(A|B)
# print(A.union(B))
# print(A&B)
# print(A.intersection(B))
# print(A-B)
# print(A^B)

# str=["flower",
#      "flow",
#      "flight"]
# ans=""
# for j in range(min(len(str) for s in str)):
#     for i in range(1,len(str)):
#         if str[0][j]!=str[i][j]:
#             break
#     else:
#         ans+=str[0][j]
# print(ans)

# arr = [
#     {"category": "fashion", "amount": 1000},
#     {"category": "fashion", "amount": 2000},
#     {"category": "asdfgh", "amount": 2000}
# ]
# total = {}
# for i in arr:
#     c= i["category"]
#     if c in total:
#         total[c]+=i["amount"]
#     else:
#         total[c]=i["amount"]
# print(total)


# student = {"name": "Mina", "age": 21, "city": "Pune"}
# student.update({"course":["python",{"marks": 98}]})
# print(student["course"][1]["marks"])

# person={1:"hello",True:"hey",False:"hii",0:"There","Greetings":"Morning"}
# print(person)

fruits = ["apple","pear","apple","mango","pear","apple"]
count = {}
for i in fruits:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count)

