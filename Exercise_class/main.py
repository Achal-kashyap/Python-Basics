
# print(file.read(7),end="")
# print(file.readline(),end="")
# print(file.readlines())
# count=0
# for line in file:
#     if line.strip()!="":
#         count+=1
# file.close()
# print(count)
# file = open("notes.txt", "r", encoding="utf-8")
# fruits = file.read()
# fruits =fruits.replace("[", "").replace("]", "").replace('"', "")
# fruits=fruits.split(",")

# def fre():
#     count = {}
#     for i in fruits:
#         if i in count:
#             count[i] += 1
#         else:
#             count[i] = 1
#     print(count)
# fre()
# file.close()

with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read())
    print(file.close)
    print(file.closed)
print(file.closed)
