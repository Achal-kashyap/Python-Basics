word = input("Enter string: ")
target = input("Enter target character: ")

for ch in word:
    print(ch, end=" ")
    if ch == target:
        break
print("\n")
