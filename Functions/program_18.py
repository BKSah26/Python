list1 = [2, 4, 6, 8, 10]
def f1():
    b = list1
    b[2]+=3
    b[0] = 5
    print(b)
print(list1[0]+list1[4]+list1[-3])
print(f1())
print(list1[0]+list1[4]+list1[-3])