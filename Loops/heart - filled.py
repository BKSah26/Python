#program to generate pattern using nested loop
for row in range(6):
    for col in range(7):
        if (row == 0 and col%3 != 0):
            print("*", end="")
        elif (row == 1 and col%1 == 0):
            print("*", end="")
        elif (row == 2 and row+col > 1 and row+col < 9):
            print("*", end="")
        elif (row == 3 and row+col > 3 and row+col < 9):
            print("*", end="")
        elif (row == 4 and row+col > 5 and row+col < 9):
            print("*", end="")
        elif (row == 5 and row+col > 7 and row+col < 9):
            print("*", end="")
        else:
            print(" ", end="")
    print()

            