div_numbers = list(map(int, input("Enter list integers: ").split()))


for num in div_numbers:
    if num < 0:
        continue
    if num % 4 == 0 and num % 6 == 0:
        print(f"Found: {num}")
        break
else:
    print("No matching number")
print()
