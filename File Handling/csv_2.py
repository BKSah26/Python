import csv

fh = open("student_2.csv", "w")
writer = csv.writer(fh)
list1 = ["Roll No", "Name", "Marks"]
writer.writerow(list1)
opt = "Y"
while opt.upper() == "Y":
    rno = int(input("Enter roll no:"))
    name = input("Enter name:")
    marks = float(input("Enter marks:"))
    list2 = [rno, name, marks]
    writer.writerow(list2)
    opt = input("Do you want to add another entry? Y/N:")
fh.close()