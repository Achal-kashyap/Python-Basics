numbers_list = list(map(int, input("Enter integers separated by space: ").split()))

for num in numbers_list:
    if num == 0:
        continue
    if num == -1:
        break
    print(num, end=" ")
else:
    print("\nAll values processed")
print()
