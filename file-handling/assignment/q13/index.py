# word=input("enter a word")
# with open("message.txt","r",encoding="utf-8") as file:
#     data=file.read()

# words=data.lower().split()
# count=words.count(word.lower())
# print(count)

words= ["ate", "tea","hello","eta", "cat", "tac"]
result=[]
for i in range(len(words)):
    group=[]
    for j in range(len(words)):
        if len(words[i])==len(words[j]):
            for ch in words[i]:
                if words[i].count(ch)==words[j].count(ch):
                    continue
                else:
                    break
            else:
                group.append(words[j])
    if group not in result:
        result.append(group)
print(result)



words = ["listen", "silent", "hello", "enlist", "cat", "tac"]
result = []
for word in words:
    group =[]
    for w in words:
        if sorted(word) == sorted(w):
            group.append(w)
    if group not in result:
        result.append(group)
print(result)