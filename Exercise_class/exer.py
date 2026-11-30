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


mul= lambda a,b:a*b
print(mul(4,5))
