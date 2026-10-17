marks = list(map(int, input("Enter marks separated by space: ").split()))
for m in marks:
    if m < 40:
        continue
    print(m, end=" ")
print("\n")
