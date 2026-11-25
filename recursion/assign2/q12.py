# Write reverse_text(text) that returns the characters of a string in reverse order using recursion.

def reverse_text(text):
    if text == "":
        return ""
    return reverse_text(text[1:]) + text[0]
print(reverse_text("8465123"))