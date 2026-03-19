fh = open("shinchan_1.txt", "r")
data = fh.readlines()
for items in data:
    print(items)
fh.close()
