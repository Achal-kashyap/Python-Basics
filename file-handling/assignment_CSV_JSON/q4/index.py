# Problem statement: Read student.json and display the student's name, age and course.

import json
with open("student.json","r") as file:
    output=json.load(file)

    print(output['name'],output['age'],output['course'])