import csv
new=[103, "Amit"]
with open("employee.csv","a",newline="") as file:
    output=csv.writer(file)
    output.writerow(new)
