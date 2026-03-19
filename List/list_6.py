#Program to find the average of marks of a student
def avg(l):
    count = 0
    sum = 0
    for i in l:
        sum+=i
        count+=1
    avg = sum/count
    return avg

no_of_sub = int(input("Enter the number of subjects:"))
l1 = list()
for i in range(no_of_sub):
    marks = int(input("Enter marks:"))
    l1.append(marks)
print(avg(l1))