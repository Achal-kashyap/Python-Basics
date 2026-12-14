# Read source.txt and copy its entire text into destination.txt using with open(). Replace any existing destination content. Preserve blank lines.

with open("source.txt","r",encoding="utf-8") as file:
    data=file.read()

with open("destination.txt","w",encoding="utf-8") as file:
    file.write(data)