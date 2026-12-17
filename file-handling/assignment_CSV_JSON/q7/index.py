import csv
with open("students.csv","r")  as file:
    output=csv.reader(file)
    header=next(output)

    with open("passed.csv","w",newline="") as newfile:
        writer=csv.writer(newfile)
        writer.writerow(header)
        for row in output:
            if int(row[1])>=40:
                writer.writerow(row)




