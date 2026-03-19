import pickle
fh = open("student.dat", "rb")
try:
    while True:
        data = pickle.load(fh)
        print(data)
except EOFError:
    fh.close()
