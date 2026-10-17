
string_val = input("Enter string: ")
target_ch = input("Enter target character: ")

for ch in string_val:
    if ch == target_ch:
        print("Character exists")
        break
else:
    print("Character missing")
print()
