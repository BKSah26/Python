#program to generate pattern using nested loop
l0 = [0, 1, 2, 5, 7, 11, 12, 15, 18]
l1 = [0, 5, 7, 10, 15, 17]
l2 = [0, 1, 2, 5, 7, 10, 15, 16]
l3 = [0, 5, 7, 10, 15, 17]
l4 = [0, 6, 11, 12, 15, 18]
for row in range(5):
    for col in range(19):
        if row == 0 and col in l0:
            print("*", end="")
        elif row == 1 and col in l1:
            print("*", end="")
        elif row == 2 and col in l2:
            print("*", end="")
        elif row == 3 and col in l3:
            print("*", end="")
        elif row == 4 and col in l4:
            print("*", end="")
        else:   
            print(" ", end="")
    print()
