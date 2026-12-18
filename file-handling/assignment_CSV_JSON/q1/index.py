# Problem statement: Read students.csv and print each student's name and marks. Do not print the header.


import csv

with open("students.csv", "r") as file:
    data = csv.reader(file)
    next(data)
    for row in data:
        print(row[0] + " : "+ row[1])
