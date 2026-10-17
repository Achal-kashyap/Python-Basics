word_input = input("Enter word: ")
count = 0
for ch in word_input:
    if ch in "aeiouAEIOU":
        continue
    count += 1
print("Non-vowel count:", count)
print()
