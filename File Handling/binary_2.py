import pickle
with open("shinchan_1.dat", "rb") as fh:
    try:
        while True:
            data = pickle.load(fh)
            print(data)
    except EOFError:
        print(end="")