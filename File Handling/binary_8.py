import pickle

fh = open("student.dat", "rb")
rno = int(input("Enter roll no to search:"))
found = False
try:
    while True:
        data = pickle.load(fh)
        if data["Roll No"] == rno:
            print(data)
            found = True
except EOFError:
    if found == False:
        print("No matching records found.")
    else:
        print("Search successful.")
    fh.close()
