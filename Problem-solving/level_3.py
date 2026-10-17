1.
# n=input("enter a number")
# count=0
# for ch in n:
#     if ch.isdigit():
#         count+=1
# print(count)

2.
# n=input("enter a number")
# sum=0
# for ch in n:
#     if ch.isdigit():
#         sum+=int(ch)
# print(sum)

3.
# n=input("enter a number")
# pro=1
# for ch in n:
#     if ch.isdigit():
#         pro*=int(ch)
# print(pro)

4.
# number =356
# reverse = 0

# while number > 0:
#     digit = number % 10
#     reverse = reverse * 10 + digit
#     number = number // 10

# print("Reverse:", reverse)

5.
# n = input("Enter str: ")

# i = 0
# j = len(n) - 1
# palindrome = True
# while i < j:
#     if n[i] != n[j]:
#         palindrome = False
#         break
#     i += 1 
#     j -= 1
# if palindrome:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

6.
# n=int(input("enter  a number"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("Prime Number")
# else:
#     print("Not A Prime Number")

7.
n= int(input("enter a num..."))
for n in range(2,n+1):
    prime=True
    for i in range(2,n):
        if n%i==0:
            prime=False
            break
    if prime:
        print(n)

8.
