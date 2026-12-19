import csv

def load_inventory(file_path):
    products=[]

    with open(file_path,"r",encoding="utf-8-sig",newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:
            products.append(row)


        return products