text = input("Enter string: ")
char_to_remove = input("Enter character to remove: ")

for ch in text:
    if ch == char_to_remove:
        continue
    print(ch, end="")
print("\n")
