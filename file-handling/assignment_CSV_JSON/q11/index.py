# 2. Convert JSON to CSV
# Problem statement: Read employees.json and create employees.csv with the columns id,name,department in that order. Preserve the order of records and include the header even for an empty JSON list.

import json
import csv

with open("employee.json","r") as file:
    data=json.load(file)

with open("employee.csv","w",newline="") as file:
    writer=csv.writer(file)

    writer.writerow(["id","name","department"])
    for row in data:
        writer.writerow([row['id'],row['name'],row['department']])