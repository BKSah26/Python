import pickle
fh = open("shinchan_1.dat", "wb")
opt = "Y"
while opt.upper() == "Y":
    line = input("Enter line:")
    pickle.dump(line, fh)
    opt = input("Do you wish to enter another line? Y/N:")
fh.close()