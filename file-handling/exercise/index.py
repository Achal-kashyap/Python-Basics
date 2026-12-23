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


# with open('indexx.txt','r',encoding="utf-8") as file:
#     text=file.read()
# lines=len(text.splitlines())
# words=len(text.split())
# characters=len(text)
# summary = f'Lines: {lines}\nWords: {words}\nCharacters: {characters}\n'
# with open('summary.txt', 'w', encoding='utf-8') as file:
#     file.write(summary)
# print(summary, end='')


# import csv
# with open('students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         marks1 = int(row['marks1'])
#         marks2 = int(row['marks2'])
#         marks3 = int(row['marks3'])
#         total = marks1+marks2+marks3
#         average = total/3
#         if marks1 >= 80 or marks2 >= 80 or marks3 >= 80:
#             print("name:",row['name'])
#             print("Total:",total)
#             print("Avg:",round(average,2))


# nums = [1,1,2, 3, 1]
# set=set(nums)
# if len(set)<len(nums):
#     print(True)
# else:
#     print(False)


# s = "anagram"
# t = "nagaram"
# freq={}
# if len(s)==len(t):
#     for i in s:
#         if i not in freq:
#             freq[i]=1
#         else:
#             freq[i]+=1
#     for j in t:
#         if j in freq:
#             freq[j]-=1
#         else: 
#             break
#     if all(value==0 for value in freq.values()):
#         print(True)
#     else:
#         print(False)
# else:
#     print(False)

# magazine = "ab"
# ransomNote = "aa"
# freq={}
# for i in magazine:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# result=True
# for j in ransomNote:
#     if j in freq and freq[j]>0:
#         freq[j]-=1
#     else:
#         result=False
#         break
# print(result)


# s = "lleetcode"
# freq={}
# for i in s:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# for i in range(len(s)):
#     if freq[s[i]]==1:
#         print(i)
#         break

# str="manypocopans"
# for i in range(len(str)):
#     if str[i]=="o":
#         print(str.index("o"))
#         break


# s = "abcd"
# t = "abcde"
# freq={}
# for i in s:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# print(freq)
# for j in t:
#     if j in freq:
#         freq[j]-=1
#     else:
#         result=j
#         break
# print(result)


# nums =[3,2,3,3,2,2,2]
# freq={}
# for i in nums:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# if freq[i]>len(nums)//2:
#     print(i)
# else:
#     print("nothing")


# import json
# with open("student.json","r",encoding="utf-8") as file:
#     data=json.load(file)
# print(file)



# nums = [2, 3, 1,1]
# freq={}
# result=False
# for i in nums:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# for j in nums:
#     if freq[j]>1:
#         result=True
#         break
# print(result)


# nums1 = [1, 2, 2, 1]
# nums2 = [2, 2]
# s=set(nums1)
# result=[]
# for i in nums2:
#     if i in s and i not in result:
#         result.append(i)
# print(result)


# nums1 = [1, 2, 2, 1]
# nums2 = [2, 2]

# freq={}
# for i in nums1:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# result=[]
# for j in nums2:
#     if j in freq and freq[j]>0:
#         result.append(j)
#         freq[j]-=1
# print(result)

# s = "tree"
# freq={}
# for i in s:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# sorted_f=sorted(freq.items(), key=lambda x:x[1], reverse=True)
# result=""
# for ch,count in sorted_f:
#     result+=ch*count
# print(result)


# score = [1,10,5, 4, 3, 2, 1]
# t=sorted(score,reverse=True)
# rank={}

# for i in range(len(t)):
#     if i==0:
#         rank[t[i]]="Golden"
#     elif i==1:
#         rank[t[i]]="silver"
#     elif i==2:
#         rank[t[i]]="Bronze"
#     else:
#         rank[t[i]]= str(i+1)
# result=[]

# for i in score:
#     result.append(rank[i])
# print(result)


# nums = [100, 4, 200, 1, 3, 2]
# s=set(nums)
# longest=0
# for i in s:
#     if i-1 not in s:
#         count=1
#         num=i

#         while num+1 in s:
#             count+=1
#             num+=1

#         longest=max(longest,count)
# print(longest)


# nums = [1, 1, 1]
# k = 2
# dict={0:1}
# total=0
# count=0
# for i in nums:
#     total+=i
#     rem=total-i


# import json

# student = {'name': 'Neha', 'marks': 90, 'passed': True}
# with open('result.json', 'w', encoding='utf-8') as file:
#     json.dump(student, file, indent=4, ensure_ascii=False)


# import json
# with open('student.json', 'r', encoding='utf-8') as file:
#     students = json.load(file)
# print(students[0]['name'])
# for student in students:
#     if student['marks'] >= 80:
#         print(student['name'], student['marks'])
        
# student.append({'name': 'Priya', 'marks': 85})

# with open('students.json', 'w', encoding='utf-8') as file:
#     json.dump(students, file, indent=4)


# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     print(a / b)
# except Exception as error:
#     print("Error: ",error)
# else:
#     print(a/b)
# print("program completed")


# try:
#     with open("students.txt", "r", encoding="utf-8") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("Student file not found")


# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number
# except ValueError:
#     print("Invalid input")
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# else:
#     print("Result:", result)
# finally:
#     print("Finished")

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    return marks

try:
    marks = int(input("Enter marks: "))
    print(validate_marks(marks))
except ValueError as error:
    print(error)