file=open("sub.txt","r",encoding="utf-8")
for i in range(2):
    print(file.readline(),end="")
file.close