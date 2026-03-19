fh1 = open("poem.txt", "r")
data_1 = fh1.readlines()
data_2 = str()
for lines in data_1:
    lines = lines.split()
    for words in lines:
        if lines[len(lines) - 1] == words:
            if words.lower() == "the":
                data_2+=words+"m"+"\n"
            else:
                data_2+=words+"\n"
        else:
            if words.lower() == "the":
                data_2+=words+"m"+" "
            else:
                data_2+=words+" "

fh2 = open("poem.txt", "w")
fh2.write(data_2)

fh1.close()
fh2.close()