fh = open("shinchan_1.txt", "r")
data = fh.readlines()
for items in data:
    items = items.split()
    for words in items:
        print(words)
fh.close()
