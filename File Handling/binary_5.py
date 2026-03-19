import pickle

with open("employee.dat", "rb") as fh:
    try:
        while True:
            data = pickle.load(fh)
            print(data)
    except EOFError:
        fh.close()