lst = list(map(int, input("Enter list integers: ").split()))
target_num = int(input("Enter target: "))

for num in lst:
    if num == target_num:
        print("Found")
        break
else:
    print("Not found")
print()
