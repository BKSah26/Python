dict1 = {"January":31, "February":28, "March":31, "April":30, "May":31, "June":30, "July":31, "August":31, "September":30, "October":31, "November":30, "December":31}

#No of days in a month searched by user
month = input("Enter month name:")
print(dict1[month])

#Sorting the months in alphabetical order
list1 = list()
for items in dict1:
    list1.append(items)
list1.sort()
for items in list1:
    print(items)

#Months with 31 days
list2 = list()
for items in dict1:
    if dict1[items] == 31:
        list2.append(items)
for i in list2:
    print(i)

#Sorting the months by no of days
list3 = list()
for items in dict1:
    l1 = [dict1[items], items]
    list3.append(l1)
list3.sort()
for i in list3:
    i[0], i[1] = i[1], i[0]
print(list3)