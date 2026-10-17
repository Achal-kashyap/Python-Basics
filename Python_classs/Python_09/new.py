# # num=int(input("enter a three digit no..."))
# # a=num//100
# # b=(num//10)%10
# # c=num%10
# # print(a+b+c)


# # num1=int(input("enter your num..."))
# # a=num1//100
# # b=(num1//10)%10
# # c=num1%10
# # if a>=b and a>=c:
# #     print(a)
# # elif b>=a and b>=c:
# #     print(b)
# # else:
# #     print(c)



# # a=int(input())
# # b=int(input())
# # c=int(input())
# # count1=0
# # count2=0
# # if a%2==0:
# #     count1+=1
# # if b%2==0:
# #     count1+=1
# # if c%2==0:
# #     count1+=1
# # if a%2!=0:
# #     count2+=1
# # if b%2!=0:
# #     count2+=1
# # if c%2!=0:
# #     count2+=1
# # print(count1)
# # print(count2)


# # num2=int(input("Enter your number..."))
# # a=num2//100
# # b=(num2//10)%10
# # c=num2%10
# # count1=0
# # count2=0
# # if a%2==0:
# #     count1+=1
# # if b%2==0:
# #     count1+=1
# # if c%2==0:
# #     count1+=1
# # if a%2!=0:
# #     count2+=1
# # if b%2!=0:
# #     count2+=1
# # if c%2!=0:
# #     count2+=1
# # print(count1)
# # print(count2)


# # a=int(input("Enter your first number..."))
# # b=int(input("Enter your second number..."))
# # c=int(input("Enter your third number..."))
# # larger=0
# # middle=0
# # shorter=0
# # if a>b and a>c:
# #     larger=a
# # elif b>a and b>c:
# #     larger=b
# # else:
# #     larger=c

# # if b>a or a<c and c>a or a<b:
# #     middle=a
# # elif a>b or b<c and c>b or b<a:
# #     middle=b
# # else: 
# #     middle=c

# # if a<b and a<c:
# #     shorter=a
# # elif b<a and b<c:
# #     shorter=b
# # else:
# #     shorter=c
# # print(larger, middle, shorter)

# # a=int(input("Enter a number..."))
# # b=int(input("Enter your second number..."))
# # c=int(input("Enter your third number..."))
# # if a==b or a==c:
# #     print("number mached to another number")
# # else:
# #     print("no number matched")
   
# # a=int(input("Enter a number..."))
# # b=int(input("Enter your second number..."))
# # c=int(input("Enter your third number..."))
# # larger=0
# # if a>b and a>c:
# #     larger=a
# # elif b>a and b>c:
# #     larger=b
# # else:
# #     larger=c

# # if a+b<larger or b+c<larger or c+a<larger:
# #     print("invalid")
# # else:
# #     print("valid")

# # seconds=int(input("enter the no. of seconds...."))
# # min=seconds/60
# # hours=seconds/3600
# # print(hours, min)
   
# # units=int(input("enter the number og units..."))
# # if units>0 and units<=100:
# #     print(units*5, "₹")
# # elif units>100 and units<=200:
# #     print(units*7, "₹")
# # elif units>200 and units<=300:
# #     print(units*10, "₹")
# # elif units>300:
# #     print(units*12, "₹")
# # else:
# #     print("noooo")

# # a=int(input("Enter a number..."))
# # b=int(input("Enter your second number..."))
# # c=int(input("Enter your third number..."))
# # larger=0
# # if a>b and a>c:
# #     larger=a
# # elif b>a and b>c:
# #     larger=b
# # else:
# #     larger=c

# # if a**2+b**2==larger**2 or b**2+c**2==larger**2 or c**2+a**2==larger**2  :
# #     print("yes")
# # else:
# #     print("no")

# # a = int(input("Enter first number: "))
# # b = int(input("Enter second number: "))

# # if abs(a - 100) < abs(b - 100):
# #     print(a, "is closer to 100")
# # elif abs(b - 100) < abs(a - 100):
# #     print(b, "is closer to 100")
# # else:
# #     print("Both are equally close")
# a=int(input("enter bill"))

# if a>0 and a<=100:
#     bill=a*5
#     print(bill)
# elif a>100 and a<=200:
#     bill= 100*5+((a-100)*7)
#     print(bill)
# elif a>200:
#     bill=100*5+100*7+(a-200)*10
#     print(bill)
# else:
#     print("sadf")

# n = 10
# count = 0

# for i in range(1, n + 1):
#     if i % 3 == 0:
#         count = count + 1

# # print(count)
# row=5
# for i in range(1,row+1):
    
#     for j in range(row-i):
#         print(" ",end="")

#     for k in range(i):
#         print("*",end=" ")
#     print()
# for i in range(row,0,-1):

#     for j in range(row):
#         print(" ",end="")

#     for k in range(i):
#         print("*",end=" ")
#     print()

row = 5

for i in range(1, row + 1):

    for j in range(row - i):
        print(" ", end="")

    for k in range(i):
        print("*", end=" ")

    print()


for i in range(row - 1, 0, -1):

    for j in range(row - i):
        print(" ", end="")

    for k in range(i):
        print("*", end=" ")

    print()