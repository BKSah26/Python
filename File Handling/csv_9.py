import csv

fh = open("employee.csv", "r")
list1 = list()
reader = csv.DictReader(fh)
for rows in reader:
    list1.append(rows)
for data in list1:
    print(data)
fh.close()