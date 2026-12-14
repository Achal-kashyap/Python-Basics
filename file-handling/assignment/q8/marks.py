# Read integer marks from marks.txt, one per line. Ignore blank lines. Display the total and average. If no marks exist, display No marks available.
with open("marks.txt","r",encoding="utf-8") as file:
    list=[]
    for line in file:
        line=line.strip()

        if line!="":
            list.append(int(line))

if len(list)==0:
    print("no marks obtained")
else:
    total=sum(list)
    avg=total/len(list)
    print(total)
    print(avg)