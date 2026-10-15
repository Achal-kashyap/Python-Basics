# def addition(a,b):
#     a=int(input("enter ur first number"))
#     b=int(input("enter ur second number"))
#     return a+b
# print(addition(5,5))

# def sub(a,b):
#     a=int(input("enter ur first number"))
#     b=int(input("enter ur second number"))
#     return a-b
# print(sub(5,5))

# def mul(a,b):
#     a=int(input("enter ur first number"))
#     b=int(input("enter ur second number"))
#     return a*b
# print(mul(5,5))

# def div(a,b):
#     a=int(input("enter ur first number"))
#     b=int(input("enter ur second number"))
#     return a/b
# print(div(5,5))

# def floor(a,b):
#     a=int(input("enter ur first number"))
#     b=int(input("enter ur second number"))
#     return a//b
# print(floor(5,5))


# def loop(n):
#     digits = []
#     for ch in str(n):
#         digits.append(int(ch))
#     return digits

# print(loop(1234))
# for i in range(10):
#     print(loop(12345678))

# def isnumber(a):
#     if a%2==0:
#         return 'even'
#     else:
#         return 'odd'
# print(isnumber(a=int(input("enter a number"))))


# def prime(n):
#     if n <= 1:
#         return "Not Prime"
#     for i in range(2, n):
#         if n % i == 0:
#             return "Not Prime"
#     return "Prime"
# print(prime(n=int(input("enter ur number"))))



# def firstunique(arr):
#     for i in range(len(arr)):
#         unique = True
#         for j in range(len(arr)):
#             if i != j and arr[i]==arr[j]:
#                 unique = False
#                 break
#         if unique:
#             return arr[i]
#     return
# print(firstunique([4, 5, 1,2, 1, 4, 5]))

# def count(arr):
#     even_c=0
#     odd_c=0
#     for i in range(len(arr)):
#         if arr[i]%2==0:
#             even_c+=1
#         else:
#             odd_c+=1
#     return even_c,odd_c
# print(count([7,7,5,2,1,3,6]))


# def second_largest(arr):
#     l=0
#     s_l=0
#     for i in range(len(arr)):
#         if arr[i]>l:
#             s_l=l
#             l=arr[i]
#         elif arr[i]>s_l and arr[i]<l:
#             s_l=arr[i]
#     return s_l

# print(second_largest([74,51,23,66,89,45]))

# def check_balance(balance):
#     print("Current Balance: ₹", balance)
#     return balance

# def credit(balance):
#     amount = int(input("Enter credit amount: "))

#     if amount > 0:
#         balance += amount
#         print("Amount credited successfully")
#         print("balance",balance)
#     else:
#         print("Invalid amount")
#     return balance

# def withdraw(balance):
#     amount = int(input("Enter withdrawal amount: "))
#     if amount <= 0:
#         print("Invalid amount")
#     elif amount > balance:
#         print("Insufficient balance")
#     else:
#         balance -= amount
#         print("Amount withdrawn successfully")
#         print("balance",balance)
#     return balance

# def main():
#     balance = 30000 
#     while True:
#         print("1. Credit")
#         print("2. Withdraw")
#         print("3. Check Balance")
#         print("4. Exit")
#         choice = int(input("Choose an option: "))
#         if choice == 1:
#             balance = credit(balance)


#         elif choice == 2:
#             balance = withdraw(balance)
#         elif choice == 3:
#             check_balance(balance)

#         elif choice == 4:
#             print("Thank you!")
#             break
#         else:
#             print("Invalid choice")
# main() 

a=10
b=20
c=40
def add(a,b):
    c=a+b
    return c
def sub(a,b):
    return a-b

print(sub(add(a,b),c))

def cal(a, b):
    total = a + b
    diff = a - b
    return total, diff

answer = cal(10, 4)
print(answer)

def cal(a, b):
    total = a + b
    diff = a - b
    return total, diff

total, diff = cal(10, 4)
print(total, diff)

