import json
import csv

with open("employee.json","r") as file:
    data=json.load(file)

with open("employee.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(['id','name','department'])

    for row in data:
        writer.writerow([row['id'],row['name'],row['department']])