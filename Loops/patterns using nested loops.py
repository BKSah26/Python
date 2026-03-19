#program to generate patterns using nested loops
for i in range(6):
    for j in range(i):
        print("*", end="")
    print()

for i in range(6, 0, -1):
    for j in range(i):
        print(j+1, end="")
    print()

for i in range(6):
    for j in range(65, 65+i):
        print(chr(j), end="")
    print()

