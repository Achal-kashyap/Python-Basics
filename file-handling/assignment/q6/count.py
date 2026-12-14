# Read notes.txt using with open() and count its lines, including blank lines. An empty file should produce zero.

with open("count.txt","r",encoding="utf-8") as file:
    lines=file.readlines()
    count=len(lines)

print(count)