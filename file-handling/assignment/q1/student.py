# 1. Create a Student File
# Create students.txt using write mode. Write the given name into the file and close it.

file=open("students.txt","w",encoding="utf-8")
print(file.write("Rahul"))