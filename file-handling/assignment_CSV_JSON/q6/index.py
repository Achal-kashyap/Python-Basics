import csv
total=0
count=0
with open("marks.csv","r") as file:
    output=csv.reader(file)
    next(file)

    for row in output:
        total+=int(row[1])
        count+=1

if count==0:
    print("no record")
else:
    avg=total/count
    print(total)
    print(round(avg))
