import csv
search=input("enter a product name")
f=False
with open("product.csv","r") as file:
    output=csv.reader(file)
    next(output)

    for row in output:
        if row[0].lower()==search.lower():
            print(row[0]+" :"+row[1])
            f=True
            break
if f==False:
    print("no such property")