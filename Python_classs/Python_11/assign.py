# # for i in range(1,6):
# #     print("Hello")

# # for i in range(0,10):
# #     print(i, end=" ")

# # for i in range(1,11):
# #     print(i)

# # for i in range(10,0,-1):
# #     print(i)

# # for i in range(5,51,5):
# #       print(i)

# # for i in range(2,21,2):
# #     print(i)

# # for i in range(1,20,2):
# #     print(i)

# # for i in range(3,19,3):
# #     print(i)

# # for i in range(20,1,-2):
# #     print(i)

# # n=int(input("enter a positive number..."))
# # for n in range(1,n):
# #         print(n)

# # n=int(input("enter a even number..."))
# # if n%2==0:
# #     for n in range(2,n,2):
# #         print(n)
# # else:
# #     print("please enter a even number!") 

# # n=int(input("enter a odd number..."))
# # if n%2!=0:
# #     for n in range(1,n,2):
# #         print(n)
# # else:
# #     print("please enter a odd number!") 

# # n=int(input("enter a number..."))
# # for n in range(1,n):
# #     if n%3==0:
# #         print(n)

# # n=int(input("enter a number..."))
# # for n in range(1,n):
# #     if n%3==0 and n%2==0:
# #         print(n)

# # n=int(input("enter a number..."))
# # count=0
# # for n in range(2,n,2):
# #     count=count+1 
# # print(count) 
   
# # n=int(input("enter a number..."))
# # add=0
# # for n in range(1,n+1):
# #     add=add+n
# # print(add)

# # n=int(input("enter a number..."))
# # sum=0
# # for n in range(2,n,2):
# #     sum=sum+1 
# # print(sum) 

# # n=int(input("enter a number..."))
# # sum=0
# # for n in range(1,n,2):
# #     sum=sum+1 
# # print(sum) 

# # a=int(input("enter a number.."))
# # for i in range(1,11):
# #     print(f"{a} * {i} = {a*i}")

# # n=int(input("enter a number..."))
# # mul=1
# # for n in range(1,n+1):
# #     mul=mul*n
# # print(mul)

# # n=input("enter yorr string...")
# # for ch in n:
# #     print(ch)

# # n=input("enter yorr string...")
# # for ch in n:
# #     print(ch, end=" ")

# # n=input("enter a num...")
# # count=0
# # for ch in n:
# #     count=count+1
# # print(count)

# # n=input("enter a string...")
# # print(n.count("a"))


# # n=input("enter your string...")
# # count=0
# # for i in n:
# #     if i>="A" and i<="Z":
# #         count=count+1
# # print("uppercase")


# # n=int(input("enter a number"))
# # fact=1
# # for i in range(1,n+1):
# #     fact=fact*i
# # print(fact)

# # n=int(input("enter your character..."))
# # for i in range(1,n+1):
# #     print("*"*i)

# # num=int(input("enter your number..."))
# # for n in range(2,num+1):
# #     count=0
# #     for i in range(1,n+1):
# #         if n%i==0:
# #             count+=1

# #     if count==2:
# #         print(n)

# # name=input("enter")
# # lenth=(len(name))
# # con=""
# # for i in range(lenth-1,-1,-1):
# #     con=con+name[i]
# # if name==con:
# #     print("yes")
# # else:
# #     print("no")

# # n=input("enter a number...")
# # largest=0
# # for ch in n:
# #     if int(ch)>largest:
# #       largest==int(ch)
# # print(largest)

# # n=int(input("Enter a number..."))
# # sum=0
# # for i in range(1,n):
# #     digit=n%10
# #     if digit%2==0:
# #         sum+=digit
# #     n=n//10
# # print(sum)


# # n=int(input("enter a number..."))
# # l=0
# # sl=0
# # for i in range(n):
# #     digit=n%10
# #     n=n//10

# # if digit>l:
# #         sl=l
# #         l=digit
# # elif digit>sl and digit!=n:
# #          sl=digit

# # print(l)
# # print(sl)


# # n=int(input("enter your number..."))
# # sum=0
# # for i in range(n):
# #     digit=n%10
# #     n=n//10

# #     if digit%3==0:
# #         sum+=digit
# # print(sum)

# # n=int(input("enter a number..."))
# # count=0
# # for i in range(n):
# #     digit=n%10
# #     n=n//10

# #     if n>5:
# #         count+=1
# # print(count)

# # n=int(input("entre a five digit no."))
# # count=0
# # for i in range(5):
# #     digit=n%10
# #     n=n//10

#     if digit==0:
#         count+=1
# print(count)


# n=int(input("enter a number..."))
# sum=0
# for i in range(n):
#     digit=n%10
#     n=n//10

#     if digit%2!=0:
#         sum+=digit
# print(sum)

# n=int(input("enter a seven digit number..."))
# reverse=0
# for i in range(7):
#     digit=n%10
#     n=n//10
#     reverse=reverse*10+digit
# print(reverse)

# n=int(input("enter a seven digit number..."))
# count=0
# for i in range(7):
#     digit=n%10
#     n=n//10

#     if digit>5:
#         count+=1
# print(count)

# n=int(input("enter a seven digit number"))
# count=0
# for i in range(7):
#     digit=n%10
#     n=n//10

#     if digit%2==0:
#         count+=1
# print(count)

# n=int(input("enter a number"))
# sum=0
# for i in range(7):
#     digit=n%10
#     n=n//10

#     if digit%2!=0:
#         sum+=digit
# print(sum)

# n=int(input("enter a seven digit number..."))
# largest=0
# sl=0
# for i in range(7):
#     digit=n%10
#     n=n//10

#     if digit>largest:
#         largest=digit
#     elif digit>sl and sl<largest:
#         sl=digit
# print(largest)
# print(sl)

# n=int(input("enter a number..."))
# multi=1
# for i in range(7):
#     digit=n%10
#     n=n//10
#     multi*=digit
# print(multi)
# n=int(input("enter a number"))
# for i in range(n):
#     for j in range(n):
#         print("*", end=" ")
#     print()
# for k in range(4):
#     print("*"*4)

# n=int(input("enter a number"))
# for i in range(1,n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# n=int(input("enter a number"))
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()
    
# n=int(input("enter a number"))
# sum=0
# for i in range(1,n+1):
#     digit=n%10
#     n=n//10

#     if digit>5:
#         sum+=digit
# print(sum)

for i in range(1, 6):
    for j in range(5 - i):
        print(" ", end="")

    for k in range(i):
        print("*", end="")

    print()   

# for i in range(5, 0, -1):
#     for j in range(5 - i):
#         print(" ", end="")

#     for j in range(i):
#         print("*", end="")
#     print()
# for i in range(1, 6):
#     for j in range(5 - i):
#         print(" ", end="")
    
#     for k in range(2 * i - 1):
#         print("*", end="")
    
#     print()
# for i in range(5,0,-1):
#     for j in range(5 - i):
#         print(" ", end="")
    
#     for k in range(2 * i - 1):
#         print("*", end="")
    
#     print()

# n=int(input("enter a number"))
# i=1
# while i<=n:
#     print(i)
#     i+=1

# total=0
# passed=True
# grade=""
# for i in range(5):
#     marks=int(input("enter your marks"))
#     total+=marks
#     if marks<35:
#         passed=False
# if passed:
#     percentage=total/5
#     if percentage>=90:
#         grade="A"
#     elif percentage>=80:
#         grade="B"
#     elif percentage>=70:
#         grade="C"
#     elif percentage>=60:
#         grade="D"
#     else:
#         grade="F"

# if passed==True:
#     print(total)
#     print(grade)
# else:
#     print(total)
#     print("you are fail")


