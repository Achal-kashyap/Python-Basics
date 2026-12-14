# file = open("indexx.txt", "x+", encoding="utf-8")
# print(file.read())
# file.seek(0)
# print(file.write("hii"))


# list = []
# for i in range(6):
#     subject = input("Enter your subject: ")
#     marks = int(input("Enter your marks: "))
#     file.write(subject + ":"+str(marks) + "\n")
# file.close()

# file = open("index.txt", "r")
# for line in file:
#     data = line.strip().split(":")
#     marks = int(data[1])
#     list.append(marks)
# file.close()
# list.sort()
# top5 = list[1:len(list)]
# avg=sum(top5)/len(top5)

                                              



# file = open("index.txt", "a")
# file.write("\n5 Marks Avg: " + str(avg)+"%")
# file.close()
# 


with open('indexx.txt','r',encoding="utf-8") as file:
    text=file.read()
lines=len(text.splitlines())
words=len(text.split())
characters=len(text)
summary = f'Lines: {lines}\nWords: {words}\nCharacters: {characters}\n'
with open('summary.txt', 'w', encoding='utf-8') as file:
    file.write(summary)
print(summary, end='')