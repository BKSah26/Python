import csv

heading = ["Roll No", "Name", "Marks", ]
list1 = [{"Roll No": 1, "Name": "Chokli", "Marks": 85}, {"Roll No": 2, "Name": "Dhobi", "Marks": 89}]
fh = open("student_4.csv", "w")
writer = csv.DictWriter(fh, fieldnames=heading)
writer.writeheader()
writer.writerows(list1)
fh.close()