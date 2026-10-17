sentence = input("Enter sentence: ")
target_word = input("Enter target word: ")

words = sentence.split()
found = False

for w in words:
    if w == target_word:
        found = True
        break


if found:
    print("Found")
else:
    print("Not found")
print()
