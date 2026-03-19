fh = open("poem.txt", "r")
count = 0
data = fh.readlines()
for lines in data:
    lines = lines.split()
    if len(lines) != 0:
        if lines[0] == "And":
            count+=1
print(count, "lines start with And.")
fh.close()