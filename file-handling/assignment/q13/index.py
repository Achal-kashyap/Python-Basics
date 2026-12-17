# word=input("enter a word")
# with open("message.txt","r",encoding="utf-8") as file:
#     data=file.read()

# words=data.lower().split()
# count=words.count(word.lower())
# print(count)

# words= ["ate", "tea","hello","eta", "cat", "tac"]
# result=[]
# for i in range(len(words)):
#     group=[]
#     for j in range(len(words)):
#         if len(words[i])==len(words[j]):
#             for ch in words[i]:
#                 if words[i].count(ch)==words[j].count(ch):
#                     continue
#                 else:
#                     break
#             else:
#                 group.append(words[j])
#     if group not in result:
#         result.append(group)
# print(result)



# words = ["listen", "hello","silent", "enlist", "cat", "tac"]
# result = []
# for word in words:
#     group =[]
#     for w in words:
#         if sorted(word) == sorted(w):
#             group.append(w)
#     if group not in result:
#         result.append(group)
# print(result)





# words = ["listen", "silent", "hello", "enlist", "cat", "tac"]
# result = {}

# for word in words:
#     key = "".join(sorted(word))
#     if key not in result:
#         result[key] = []

#     result[key].append(word)
# print(list(result.values()))
# for key,value in result.items():
#     final.append(list(value))
# print(final)

# nums = [100, 4, 200, 1, 3, 2]
# nums_set=set(nums)
# longest=0
# for num in nums_set:
#     if num-1 not in nums_set:
#         count=1
#         current=num
#         while current+1 in nums_set:
#             current+=1
#             count+=1
#         longest=max(longest,count)
# print(longest)


nums = [1, 2, 3, 4]
result=[1]*len(nums)
prefix=1
for i in range(len(nums)):
    result[i]=prefix
    prefix=prefix*nums[i]

suffix = 1
for j in range(len(nums)-1,-1,-1):
    result[j]=result[j]*suffix
    suffix=suffix*nums[j]
print(result)