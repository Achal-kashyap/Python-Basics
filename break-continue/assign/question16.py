search_lst = list(map(int, input("Enter list integers: ").split()))
target_val = int(input("Enter target: "))

for num in search_lst:
    if num < 0:
        continue
    if num == target_val:
        print("Target found")
        break
else:
    print("Target not found")
print()
