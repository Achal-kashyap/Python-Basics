
import json
import csv

with open("result.json", "r") as file:
    data = json.load(file)

with open("report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "total", "average", "result"])

    for student in data:
        name = student["name"]
        marks = list(student["marks"].values())

        total = sum(marks)
        average = total / len(marks)

        if all(mark >= 40 for mark in marks):
            result = "Pass"
        else:
            result = "Fail"

        writer.writerow([name, total,average, result])
