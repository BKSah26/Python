fh = open("student.txt", "w")
opt = "Y"
while opt.upper() == "Y":
    rno = int(input("Enter roll no:"))
    name = input("Enter name:")
    marks = int(input("Enter marks:"))
    str1 = "%s, %s, %s\n"%(rno, name, marks)
    fh.write(str1)
    opt = input("Do you wish to add another entry? Y/N:")
fh.close()