with open("story.txt","r",encoding="utf-8") as file:
    data=file.read()
    words=data.split()
    print(len(words))