name = 'Aarav'                       # single quotes
city = "Ahmedabad"                   # double quotes
favorite_language = """Python"""         # single quotes
message = "Learning strings is fun!"  # double quotes

print("Name:", name)
print("City:", city)
print("Favorite Language:", favorite_language)
print("Message:", message)


empty_string = ""

print("String:", empty_string)
print("Length:", len(empty_string))
print("Data type:", type(empty_string))


text3 = "Python Programming"

print("Complete string:", text3)
print("Length:", len(text3))
print("First character:", text3[0])
print("Last character:", text3[-1])
print("Third character:", text3[2])
print("Second-last character:", text3[-2])


word4 = "Programming"

print("First character:", word4[0])
print("Second character:", word4[1])
print("Fifth character:", word4[4])
print("Last character:", word4[len(word4) - 1])


print("Last character:", word4[-1])
print("Second-last character:", word4[-2])
print("Third-last character:", word4[-3])
print("First character (negative index):", word4[-len(word4)])


full_name = "Aarav Shah"

print("Full name:", full_name)
print("First character:", full_name[0])
print("Last character:", full_name[-1])

# Find the last name's first character using indexing (find the space)
space_index = full_name.index(" ")
print("First character of last name:", full_name[space_index + 1])

text7 = "Python Programming"

print('"Python":', text7[0:6])
print('"Programming":', text7[7:19])
print('"Python Programming":', text7[:])
print("First 5 characters:", text7[:5])
print("Last 5 characters:", text7[-5:])


text8 = "ABCDEFGHIJKL"

print("Every second character:", text8[::2])
print("Every third character:", text8[::3])
print("Index 1 to 8 with step 2:", text8[1:9:2])
print("Reversed string:", text8[::-1])


text9 = "Python Programming"

print("Last 5 characters:", text9[-5:])
print("Last 10 characters:", text9[-10:])
print("Reversed using negative step:", text9[-1::-1])



text10 = "Slicing Challenge"

print("Original string:", text10)
print("1. First 3 characters:", text10[:3])
print("2. Last 3 characters:", text10[-3:])
print("3. Every second character:", text10[::2])
print("4. Reversed string:", text10[::-1])
print("5. Without first and last character:", text10[1:-1])


short_word = "Hello"
sentence_no_spaces_focus = "Python"
sentence_with_spaces = "Python is a fun language to learn"

print(f'"{short_word}" -> length: {len(short_word)}')
print(f'"{sentence_no_spaces_focus}" -> length: {len(sentence_no_spaces_focus)}')
print(f'"{sentence_with_spaces}" -> length: {len(sentence_with_spaces)}')
print("Observation: spaces are counted as characters, so sentences")
print("with more words/spaces have a noticeably larger length.")


text = "Python Programming"
last_index = len(text) - 1

print("Length of text:", len(text))
print("Last valid positive index:", last_index)
print("Last character using that index:", text[last_index])



first_name = "Aarav"
last_name = "Shah"

full_name_13 = first_name + " " + last_name
print("Full name:", full_name_13)


p_name = "Aarav"
p_age = "22"
p_city = "Ahmedabad"
p_language = "Python"

sentence14 = ("My name is " + p_name + ", I am " + p_age +
              " years old, I live in " + p_city +
              ", and my favorite programming language is " + p_language + ".")
print(sentence14)


age_number = 22

try:
    result15 = "My age is " + age_number  # this will raise a TypeError
    print(result15)
except TypeError as e:
    print("Error occurred:", e)

# Fixed using str()
result15_fixed = "My age is " + str(age_number)
print("Fixed result:", result15_fixed)


symbol = "*"

print("Repeated 3 times:", symbol * 3)
print("Repeated 5 times:", symbol * 5)
print("Repeated 10 times:", symbol * 10)


print("*" * 10)