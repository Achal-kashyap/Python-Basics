text_str = input("Enter string: ")
for i in range(len(text_str)):
    ch = text_str[i]
    if text_str.count(ch) >= 2:
        print(ch)
        break
else:
    print("No repeated character")
print()
