
import csv
import json

students = []

with open("student.csv", "r") as file:
    data = csv.reader(file)
    next(data)

    for row in data:
        student = {
            "name": row[0],
            "marks": int(row[1])
        }
        students.append(student)

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
