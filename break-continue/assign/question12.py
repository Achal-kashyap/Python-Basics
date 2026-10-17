n_div = int(input("Enter integer >= 2: "))

for i in range(2, n_div):
    if n_div % i == 0:
        print("Not prime")
        break
else:
    print("Prime")
print()
