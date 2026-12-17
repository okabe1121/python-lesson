import csv
li = []
list = 0
total = 0
with open("file/c01.csv","r") as fp:
    items = csv.reader(fp)
    next(items)
    for val in items:
        if val[1] == "北海道":
            print(f"{val[2]}{val[3]}の人口は{val[6]}人")


