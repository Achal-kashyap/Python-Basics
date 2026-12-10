from pathlib import Path
notes_path = Path(__file__).with_name("notes.txt")
with notes_path.open("r", encoding="utf-8") as file:
    print(file.read())
    print(file.closed)
print(file.closed)
