def min_val(l1):
    min_value = l1[0]
    for items in l1:
        if min_value > items:
            min_value = items
    return min_value

def sort(val):
    list1=[]
    i = 0
    length=len(val)
    i=0
    while i<length:
        ele=min_val(val)
        list1.append(ele)
        val.remove(ele)
        length-=1
    return list1

list_1 = [-1, -5, 6, 7, -5, 2, 4, 9, 3, 4, 9]
print(sort(list_1))
