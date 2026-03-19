#Program to find the position of an element in the list
def pos(l):
    elmt = int(input("Enter number to search in the list:"))
    if elmt in l:
        print(l.index(elmt), "is the position of the entered number in the list.")
    else:
        print("The entered number is not found in the list.")

l1 = [2, 4, 6, 8, 10]
pos(l1)