import pickle
fh = open("student.dat", "rb+")
rno = int(input("Enter roll no to update:"))
found = False
try:
    while True:
        pos = fh.tell()
        data = pickle.load(fh)
        if data["Roll No"] == rno:
            new_rno = int(input("Enter new roll number:"))
            data["Roll No"] = new_rno
            fh.seek(pos)
            pickle.dump(data, fh)
            found = True

except EOFError:
    if found == False:
        print("The searched record was not found.")
    else:
        print("Record updation was successful.")
    fh.close()