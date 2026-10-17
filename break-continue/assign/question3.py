numbers = list(map(int, input("Enter numbers separated by space: ").split()))
for num in numbers:
    if num < 0:
        break
    print(num, end=" ")
print("\n")
