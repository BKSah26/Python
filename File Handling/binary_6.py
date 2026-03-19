import pickle
fh = open("student.dat", "wb")
dict1 = dict()
opt = "Y"
while opt.upper() == "Y":
    rno = int(input("Enter roll no:"))
    name = input("Enter name:")
    marks = int(input("Enter marks:"))
    dict1["Roll No"] = rno
    dict1["Name"] = name
    dict1["Marks"] = marks
    pickle.dump(dict1, fh)
    opt = input("Do you want to add another entry? Y/N:")
fh.close()
