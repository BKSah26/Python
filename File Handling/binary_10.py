import pickle
fh = open("student.dat", "rb+")
found = False

try:
    while True:
        pos = fh.tell()
        data = pickle.load(fh)
        if data["Marks"] >= 91:
            data["Marks"] += 1
            fh.seek(pos)
            pickle.dump(data, fh)
            found = True
except EOFError:
    if found == False:
        print("No student has secured more than 90 marks.")
    else:
        print("Record updation done.")
    fh.close()