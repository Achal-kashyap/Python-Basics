# import json
# import csv

# with open("employee.json","r") as file:
#     data=json.load(file)

# with open("employee.csv","w",newline="") as file:
#     writer=csv.writer(file)
#     writer.writerow(['Name','Mmarks'])
#     print(data)
#     for row in data:
#         writer.writerow([row['name'],row['marks']])


# with open("employee.json","r",) as file:
#     data=json.load(file)
#     header=[]
#     remain=[]
#     for i in data[0].keys():
#         header.append(i)
#     for j in data:
#         val=[]
#         for k in j.values():
#             val.append(k)
#         remain.append(val)

# with open("employee.csv","w",newline="") as file:
#     writer=csv.writer(file)
#     writer.writerow(header)
#     writer.writerows(remain) 
