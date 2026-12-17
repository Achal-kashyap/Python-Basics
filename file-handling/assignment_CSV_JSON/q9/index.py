import json

with open("students.json","r") as file:
    output=json.load(file)

    if len(output)==0:
        print("no data")
    else:
        h=output[0]['marks']

    for student in output:
        if student['marks']>=h:
            h=student['marks']

    for student in output:
        if student['marks']==h:
            print(student['name']+": "+str(student['marks']))