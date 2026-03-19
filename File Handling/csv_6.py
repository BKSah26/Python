import csv

fh = open("student_3.csv", "r")
reader = csv.DictReader(fh)
data = list()
for rows in reader:
    data.append(rows)
for d in data:
    print(d)
fh.close()