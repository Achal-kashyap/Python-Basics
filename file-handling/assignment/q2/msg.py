# Open message.txt in read mode, display its entire content using read(), and close the file.

file=open("msg.txt","r",encoding="utf-8")
print(file.read())