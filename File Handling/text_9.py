with open("shinchan_2.txt", "w") as fh:
    opt = "Y"
    list1 = list()
    while opt.upper() == "Y":
        line = input("Enter song lyrics:")
        line += '\n'
        list1.append(line)
        opt = input("Do you wish to enter another line:")
    fh.writelines(list1)
