import csv

heading = ["Name", "Marks"]
dict1 = [{"Name": "Chokli", "Marks": 85}, {"Name": "Dhobi", "Marks": 90}]
fh = open("student_3.csv", "w")
writer = csv.DictWriter(fh, fieldnames=heading)
writer.writeheader()
writer.writerows(dict1)
fh.close()