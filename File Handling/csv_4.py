import csv

fh1 = open("employee.csv", "w")
writer = csv.writer(fh1)
list1 = ["Employee ID", "Employee Name", "Post", "Salary"]
writer.writerow(list1)
opt = "Y"
while opt.upper() == "Y":
    empID = int(input("Enter employee ID:"))
    name = input("Enter name:")
    post = input("Enter post:")
    salary = int(input("Enter salary:"))
    list2 = [empID, name, post, salary]
    writer.writerow(list2)
    opt = input("Do you want to add another entry? Y/N:")
fh1.close()

fh2 = open("employee.csv", "r", newline="\r\n")
reader = csv.reader(fh2)
empID = int(input("Enter employee ID to search:"))
for rec in reader:
    if rec[0] == empID:
        print(rec)
fh2.close()