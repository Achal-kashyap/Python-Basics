with open("raw.txt","r",encoding="utf-8") as file:
    with open("clean.txt","w",encoding="utf-8") as clean:

        for line in file:
            if line.strip()!="":
                clean.write(line)
print("ok")