import pickle
found = False
fh = open("student.dat", "rb")
try:
    while True:
        data = pickle.load(fh)
        if data["Marks"] >= 95:
            print(data)
            found = True
except EOFError:
    if found == False:
        print("No record matched.")
    else:
        print("Search successful.")
    fh.close()