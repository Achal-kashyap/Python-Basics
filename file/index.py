file = open("students.txt", "r", encoding="utf-8")
data = file.read()
print(data)
file.close()