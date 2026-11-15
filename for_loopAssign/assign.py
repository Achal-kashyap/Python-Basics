1.
# text = input("Enter a string: ")

# uppercase =0
# lowercase=0
# digit = 0
# spaces=0
# special=0
# for ch in text:

#     if ch.isupper():
#         uppercase += 1

#     elif ch.islower():
#         lowercase += 1

#     elif ch.isdigit():
#         digit+= 1
 
#     elif ch.isspace():
#         spaces += 1

#     else:
#         special += 1

# print(uppercase)
# print(lowercase)
# print(digit)
# print(spaces)
# print(special)


2.
# grade=""
# for i in range(1,11):
#     marks=int(input("enter your marks"))
#     if marks>=75:
#         grade="Excellent"
#     elif marks>=50:
#         grade="Good"
#     elif marks>=35:
#         grade="Pass"
#     else:
#         grade="Fail"
#     print(grade)
#     print (marks)

3.
# sen=input("enter")
# words = sen.split()
 
# vowels = "aeiouAEIOU"
# highest_score =0
# highest_word = ""
 
# for i in words:
#     score = 0
#     for ch in i:
#         if ch in vowels:
#             score += 2
#         elif ch.isdigit():
#             score += 3
#         elif ch.isalpha():
#             score += 1
#         else:
#             score += 4
#     print(f"{i}={score}")
#     if score > highest_score:
#         highest_score = score
#         highest_word =i
 
# print("Highest scoring word:", highest_word, "with score", highest_score)


4.
# for i in range(5):
#     password=input("enter your password")
#     condition=0
#     upper=False
#     lower=False
#     digit=False
#     condition+=1

#     if condition==5:
#         print("Strong")
#     elif condition>=3:
#         print("medium")
#     else:
#         print("weak")
    
5.
# sen="you are soo funny"
# words=sen.split()
# count1=0
# count2=0
# count3=0
# for i in words:
#     print(i,len(i))
#     if len(i)<=3:
#         count1+=1
#         print("short")
#     elif len(i)>=4 and len(i)<=6:
#         count2+=1
#         print("medium")
#     else:
#         count3+=1
#         print("long")

# print(count1)
# print(count2)
# print(count3)

6.
# for i in range(5):
#     num = int(input("Enter a number: "))
#     num1 = str(num)

#     even = 0
#     odd = 0

#     for ch in num1:
#         if int(ch) % 2 == 0:
#             even += 1
#         else:
#             odd += 1

#     print("Even =", even)
#     print("Odd =", odd)

#     if even > odd:
#         print("Even occurs more")
#     elif odd > even:
#         print("Odd occurs more")
#     else:
#         print("Equal")


7.
# text = input("Enter a string: ")

# for ch in text:
#     count = 0

#     for x in text:
#         if ch == x:
#             count += 1

# if count > 1:
#     if count == 2:
#         print(ch, "Duplicate")
#     elif count <= 4:
#         print(ch, "Repeated")
#     else:
#         print(ch, "Highly Repeated")

8.
# total = 0

# budget = 0
# regular = 0
# premium = 0
# luxury = 0

# for i in range(8):

#     price = int(input("Enter price: "))

#     total += price

#     if price < 500:
#         print("Budget")
#         budget += 1

#     elif price <= 1999:
#         print("Regular")
#         regular += 1

#     elif price <= 4999:
#         print("Premium")
#         premium += 1

#     else:
#         print("Luxury")
#         luxury += 1

# average = total / 8

# print("Total amount:", total)
# print("Budget products:", budget)
# print("Regular products:", regular)
# print("Premium products:", premium)
# print("Luxury products:", luxury)
# print("Average price:", average)

9.
# name="1Achal1" #input("enter a string")
# vowel="aeiouAEIOU"
# count=0
# v=0
# c=0
# d=0
# sc=0
# for ch in name:
#     print(ch)
#     print(name.index(ch))
#     if name.index(ch)%2==0:
#         print("even position")
#     else:
#         print("odd position")
#     if ch in vowel:
#         print("chracter is a vowel")
#         v+=1
#     elif ch.isdigit():
#         print("ch is digit")
#         d+=1
#     elif ch.isalpha:
#         print("ch is a consonent")
#         c+=1
#     else:
#         print("ch is special")
#         sc+=1

# print("vowel",v)
# print("consonents",c)
# print("digit",d)
# print("special",sc)

10.
# n=int(input("enter a number"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         if j%3==0 and j%5==0:
#             print("z",end=" ")
#         elif j%3==0:
#             print("x",end=" ")
#         elif j%5==0:
#             print("Y",end=" ")
#         else:
#             print(j,end=" ")
#     print()

11.
# invalid=False
# for i in range(5):
#     username=input("enter your username...")
#     print("length=",len(username))
#     print("First character=",username[0])
#     countd=0
#     countu=0
#     for ch in username:
#         if ch.isdigit():
#             countd+=1
#         elif ch=="_":
#             countu+=1
#         else:
#             invalid=True
#     print("digit",countd)             
#     print("underscore",countu)

#     if invalid:
#         print("invalid")
#     elif not ch.isdigit() and not ch.isalpha:
#         print("need improvement")
#     else:
#         print("valid")


# for i in range(5):

#     username = input("Enter username: ")

#     digits = 0
#     underscores = 0
#     invalid = False


#     length = len(username)
#     first = username[0]

#     for ch in username:

#         if ch.isdigit():
#             digits += 1

#         elif ch == "_":
#             underscores += 1

#         elif ch.isalpha():
#             pass

#         else:
#             invalid = True


#     if invalid:
#         print("Invalid")

#     elif not first.isalpha():
#         print("Invalid")

#     elif length < 5:
#         print("Needs Improvement")

#     elif length >= 5:
#         print("Valid")

#     print("Length:", length)
#     print("First character:", first)
#     print("Digits:", digits)
#     print("Underscores:", underscores)

12.
# sen=input("type a sentence")
# words=sen.split()
# vowels="aeiouAEIOU"
# vowel=0
# con=0
# for word in words:
#     for ch in word:
#         if ch in vowels:
#             vowel+=1
#         else:
#             con+=1
# print("Vowels=",vowel)
# print("Consonents=",con)
# if vowel>con:
#     print("vowel wins")
# elif vowel==con:
#     print("Tei")
# else:
#     print("Con wins")

13.
# for i in range(6):
#     units=int(input("Enter the no. of units"))
#     bill=0
#     if units<=100:
#         bill=5*units
#     elif units<=200:
#         bill=(5*100)+7*(units-100)
#     elif units<=400:
#         bill=(5*100)+(7*100)+10*(units-100)
#     elif units>400:
#         bill=(5*100)+(7*100)+(10*units)+15*(units-100)

#     print(bill)
#     if bill<1000:
#         print("low")
#     elif bill<=3000 and bill>=1000:
#         print("medium")
#     else:
#         print("high")

14.
# sen=input("enter a sentence")
# words=sen.split()
# vowels="aeiouAEIOU"
# vowel=0
# con=0
# for word in words:
#     for  ch in word:
#         if ch in vowels:
#             vowel+=1
#         elif ch.isalpha():
#             con+=1
# print(vowel)
# print(con)
# if vowel>con:
#     print("vowel heavy")
# elif con>vowel:
#     print("con heavy")
# else:
#     print("balanced")

15.
# matrix = []
# even=0
# odd=0
# positive=0
# negative=0
# zero=0
# largest=0
# for i in range(3):
#     row = []
#     for j in range(3):
#         num = int(input("Enter number: "))
#         row.append(num)
#     matrix.append(row)
# print(matrix)

# for i in matrix:
#     for ch in i:
#         if ch%2==0:
#             print(ch,"=even")
#             even+=0
#         else:
#             print(ch,"=odd")
#             odd+=1
#         if ch>0:
#             print("Positive")
#             positive+=1
#         elif ch<0:
#             print("Negative")
#             negative+=1
#         else:
#             print("zero")
#             zero+=1
#         if ch>largest:
#             largest=ch

# print("even count=",even)
# print("odd count=",odd)
# print(positive)
# print(negative)
# print(zero)
# print(largest)

16.
# password=input("enter a password")
# lenth=len(password)
# upper=0
# lower=0
# digit=0
# special=0
# for ch in password:
#     if ch.isupper():
#         upper+=1
#     elif ch.islower():
#         lower+=1
#     elif ch.isdigit():
#         digit+=1
#     else:
#         special+=1
# total=len(password)
# print("upper count=",upper)
# print("%",upper/total*100)
# print("lower count=",lower)
# print("%",lower/total*100)
# print("digit count=", digit)
# print("%",digit/total*100)
# print("special count", special)
# print("%",special/total*100)

17.
# vowels="aeiouAEIOU"
# vowel=0
# con=0
# high=0
# for i in range(5):
#     name=input("enter your name")
#     marks=int(input("enter your marks"))
#     for ch in name:
#             if ch in vowels:
#                 vowel+=1
#             elif ch.isalpha():
#                 con+=1
#     if marks>=90:
#         print("Grade A")
#     elif marks>=80:
#         print("Grade B")
#     elif marks>=75:
#         print("Grade C")
#     elif marks>=50:
#         print("Grade D")
#     else:
#         print("Fail")
#     if vowel>con:
#         print("vowels are more")
#     elif con>vowel:
#         print("con is  more")
#     if marks>high:
#         high=marks
# print("Highest marks",high)
    
18.
# balance=10000
# deposit_c=0
# withdrawl_c=0
# for i in range(7):
#     transation=input("enter your transaction(deposit/withdrawl)").lower()
#     amount=int(input("enter your amount"))
#     if  transation=="deposit":
#         balance+=amount
#         deposit_c+=1
#     elif transation =="withdrawl":
#         if amount<balance:
#             balance-=amount
#             withdrawl_c+=1
#         else:
#             print("kam hai balance gareeb")
#     if balance<1000:
#         print("low balance")
# print("Remainning balance",balance)
# print("deposit",deposit_c)
# print("withdrawl",withdrawl_c)

19.
# n=5
# for i in range(n):
#     for j in range(n):
#         if n%2!=0:
#             if j==0 or j==n-1 or (j==(n//2) and i==(n//2)) or i==n-1:
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")
#         elif n%2==0:
#                 if j==0 or j==n-1 or (j==(n//2) and i==(n//2)) or i==n-1:
#                     print("*",end=" ")
#                 else:
#                     print(" ",end=" ")
#     print()

# sen=input("enter a sentence")
# words=sen.split()
# digit=False
# dot=False
# at=False
# upper=False
# lower=False
# special=False
# repeated_Special=False
# for word in words:
#     for ch in word:
#         if ch.isdigit():
#             digit=True
#         elif ch==".":
#             dot=True
#         elif ch=="@":
#             at=True
#         elif ch.isupper():
#             upper=True
#         elif ch.islower():
#             lower=True
#         elif not ch.isalnum() and ch!=" ":
#             special=True
# for i in range(len(sen)-1):
#     if not sen.isalnum() and sen!=" ":
#         if sen[i]== sen[i+1]:
#             repeated_Special=True
# score=0
# if digit:
#     score+=1
# if dot:
#     score+=1
# if at:
#     score+=1
# if upper:
#     score+=1
# if lower:
#     score+=1
# if special:
#     score+=1
# if repeated_Special:
#     score+=1
# print(score)
# if score>=4:
#     print("safe")
# elif score>=2:
#     print("review")
# else:
#     print("suspicious")

20.
# n=int(input("enter a number"))
# for i in range(1,n+1):
#     for j in range(1,n+1):   
#         result=i*j
#         if result%2==0:
#             print("E",end=" ")
#         elif result%5==0:
#             print("F",end=" ")
#         elif result%2!=0:
#             print("O",end=" ")
#     print()

21.
# total=0
# discount=0
# count20=0
# count15=0
# count10=0
# count0=0
# for i in range(10):
#     price=int(input("enter your price"))
#     if price>=5000:
#         discount=price*0.20
#         count20+=1
#     elif price>=3000:
#         discount=price*0.15
#         count15+=1
#     elif price>=1000:
#         discount=price*0.10
#         count10+=1
#     else:
#         print("no discount")
#         count0+=1
#     final_price=price-discount
#     print("final price--",final_price)
#     print(price-final_price)
# print("no. products which take 20% discount",count20)
# print("no. products which take 15% discount",count15)
# print("no. products which take 10% discount",count10)
# print("no. products which take 0% discount",count0)
 
22.
# s = "aaabbccccdd"
# result = ""
# count = 1
# for i in range(len(s) - 1):
#     if s[i] == s[i + 1]:
#         count += 1
#     else:
#         result += s[i] + str(count)
#         count = 1
# result += s[-1] + str(count)
# print(result)

23.
# count_j=0
# count_m=0
# count_s=0
# count_e=0
# total=0
# for i in range (8):
#     salary=int(input("Enter your salary"))
#     total+=salary
#     if salary<25000:
#         print("Junior")
#         count_j+=1
#     elif salary<50000:
#         print("mid")
#         count_m+=1
#     elif salary<100000:
#         print("senior")
#         count_s+=1
#     else:
#         print("Executive")
#         count_e+=1
# avg=total/8
# print("Junior",count_j)
# print("Mid",count_m)
# print("Senior",count_s)
# print("Executive",count_e)
# print(avg)

24.
# sen="you cute are soo  cute"
# secretword="cute"
# words=sen.split()
# count=0
# for ch in words:
#     print(ch)
#     if ch==secretword:
#         print(secretword,"--first character is--",ch[0])
#         count+=1
#     else:
#         print("secretword not found")
# print(count)

25.
# n=5
# for i in range(n+1):
#     for j in range(n-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         if k%2==0:
#             value="E"
#         if k%2!=0:
#             value="O"
#         if k%3==0:
#             value="T"
#         if k%3==0 and k%5==0:
#             value="F"
#         print(value,end=" ")
#     print()
26.
# poor=0
# avg=0
# good=0
# exe=0
# out=0
# for i in range (10):
#     rating=float(input("enter your rating(1-10)"))
#     if  rating>=0 and rating<=3:
#         print("Poor")
#         poor+=1
#     elif rating>3 and rating<=5:
#         print("avg")
#         avg+=1
#     elif rating>5 and rating<=7:
#         print("good")
#         good+=1
#     elif rating>7 and rating<=9:
#         print("Exellent")
#         exe+=1
#     elif rating>9 and rating<=10:
#         print("Outstanding")
#         out+=1
#     else:
#         print("type valid rating value")

# print("Poor",poor)
# print("avg",avg)
# print("good",good)
# print("Exellent",exe)
# print("outstanding",out)

27.
# sen="kaif is gay and always remains a gay"
# words=sen.split()
# count=0
# for ch in words:
#     print(ch)


# s =input("enter a string")
# count = 1
# result = ""

# for i in range(1,len(s)):
#     if s[i] == s[i-1]:
#         count += 1
#     else:
#         result += s[i-1] + str(count)
#         count= 1
# result += s[-1] + str(count)
# print(result)


s = "a2b3c2"
result = ""

for i in range(0, len(s), 2):
    ch = s[i]
    count = int(s[i + 1])
    result+=ch*count
print(result)


# s = input("Enter a string: ")
# result = ""
# for i in range(len(s)):
#     if s[i] not in result:
#         count = 0
#         for j in range(len(s)):
#             if s[i] == s[j]:
#                 count += 1
#         result += s[i] + str(count)
# print(result)

# s = "19420"
# target = "420"
# found = False
# for i in range(len(s)):
#     count = 0
#     for j in range(len(target)):
#         if i + j < len(s) and s[i + j] == target[j]:
#             count += 1
#         else:
#             break
#     if count == len(target):
#         found = True
#         break
# if found:
#     print("Found")
# else:
#     print("Not Found")


# def is_palindrome(s):
#     found = True
#     for i in range(len(s) // 2):
#         if s[i]!=s[len(s)-1-i]:
#             found=False
#             break
#     return found
# s = input("enter a str")
# if is_palindrome(s):
#     print("Palindrome")
# else:
#     print("Not Palindrome")
# text = "97345420"
# target = "420"
# found = False
# for i in range(len(text) - len(target) + 1):
#     if text[i:i + len(target)] == target:
#         found = True
#         break
# if found:
#     print("Caught")
# else:
#     print("Escaped")

# s=input("enter a string")
# r=""
# for i in s:
#     r=i+r
# print(r)

# s=input("enter a string")
# r=""
# for i in s:
#     r=i+r
# if s==r:
#     print("yes")
# else:
#     print("no")

# s = input("enter a string")
# vowels = "aeiou"
# count = 0
# for i in range(len(s)):
#     for j in range(len(vowels)):
#         if s[i] == vowels[j]:
#             count += 1
#             break 
# print(count)


s = input()
count = 0
for i in range(len(s)):
    if s[i] >= '0' and s[i] <= '9':
        count += 1
print(count)