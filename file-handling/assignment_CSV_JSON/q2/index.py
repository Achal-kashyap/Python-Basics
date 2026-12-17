# Problem statement: Write the given product records into products.csv, including the header.



import csv
products = [["Pen", 10], ["Notebook", 50], ["Pencil", 5]]

with open("product.csv","w",newline="") as file:
    output=csv.writer(file)    

    output.writerow(["product","price"])
    output.writerows(products)
