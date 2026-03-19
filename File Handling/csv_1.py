import csv

fh = open("student_1.csv", "w")
writer = csv.writer(fh)
stu_rec = [["Rachin Ravindra", 17], ["Faf du Plessis", 13], ["Azmatullah Omarzai", 9]]
writer.writerows(stu_rec)
fh.close()