marks=int(input("enter your number..."))
if marks>=90:
    print("A")
elif marks>=80:
    print("B")
elif marks>=60:
    print("C")
else:
    print("Fail")
operation=input("Enter a operation(addition, subtraction, multiplication, division)...")
if operation=="addition" or operation=="subtraction" or operation=="multiplication" or operation=="division":
    num1=int(input("Enter first number"))
    num2=int(input("Enter second number"))

    if operation=="addition":
       print(num1+num2)
    elif operation=="subtraction":
       print(num1-num2)
    elif operation=="multiplication":
       print(num1*num2)
    elif operation=="division":
        print(num1/num2)
    else:
        print("please enter a valid operation!!!")
else:
    print("please enter a valid operation!!!")/
    