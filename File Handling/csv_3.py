import csv

fh = open("student_1.csv", "r", newline="\r\n")
reader = csv.reader(fh)
for rec in reader:
    print(rec)