fh = open("poem.txt", "r")
count = 0
data = fh.readlines()
for items in data:
        if items[0:3] == 'And':
                count+=1
print(count, "no. of lines begin with 'And'.")
fh.close()