with open("number.txt","r",encoding="utf-8") as file:
    with open("even.txt","w",encoding="utf-8") as even:
        with open("odd.txt","w",encoding="utf-8") as odd:

            for line in file:
                line=line.strip()
                if line!="":
                    num=int(line)

                    if num%2==0:
                        even.write(str(num)+"\n")
                    else:
                        odd.write(str(num)+"\n")
print("asdfghjkl")

