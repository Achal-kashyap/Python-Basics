message = input("Enter message: ")
with open("diary.txt", "a") as f:
    pass
with open("diary.txt", "r") as f:
    data = f.read()
with open("diary.txt", "a") as f:
    if data and not data.endswith("\n"):
        f.write("\n")
    f.write(message)
print("Message added successfully")