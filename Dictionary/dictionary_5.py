#Sorting dictionary with no. of days in a month without altering the default sequence
dict1 = {"January":31, "February":28, "March":31, "April":30, "May":31, "June":30, "July":31, "August":31, "September":30, "October":31, "November":30, "December":31}

list1 = list()
for items in dict1:
    list1.append(items)

length = len(list1)
i = 0
while i < length:
    for j in range(0, length):
        if dict1[list1[j]] < dict1[list1[i]]:
            l = [list1[j], dict1[list1[j]]]
            print(l)
            del dict1[list1[j]]
            list1.pop(j)
            length = length-1
            break
    else:
        l = [list1[i], dict1[list1[i]]]
        print(l)
        del dict1[list1[i]]
        list1.pop(i)
        length = length-1
