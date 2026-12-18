# Problem statement: Read employees.csv and calculate the employee count and total salary for each department. Save the summary in summary.json, using department names as dictionary keys and numeric values for counts and salaries.

import csv
import json

summery={}
with open("employee.csv","r") as file:
    data=csv.reader(file)
    next(data)
    for row in data:
        name=row[0]
        department=row[1]
        salary=int(row[2])

        if department not in summery:
            summery[department]={'count':0,'total':salary}
        summery[department]['count']+=1
        summery[department]['total']+=salary

with  open("employee.json","w") as file:
    json.dump(summery,file,indent=4)