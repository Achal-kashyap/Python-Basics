a=int(input("enter a row number"))
b=int(input("enter a column number"))
for i in range(1,a+1):
    for j in range(2,b+1,2):
        print(j,end=" ")
    print()