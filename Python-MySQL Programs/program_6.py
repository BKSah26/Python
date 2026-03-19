import mysql.connector as sql

conn = sql.connect(user="root", host="localhost", password="b1s2a3h4", database="student")
cur = conn.cursor()

opt = "Y"
while opt == "Y":
    roll_no = int(input("Enter roll no:"))
    name = input("Enter name:")
    dob = input("Enter DOB:")
    fee = float(input("Enter fee:"))
    query = "insert into student_4 values ({0}, '{1}', '{2}', {3})".format(roll_no, name, dob, fee)
    cur.execute(query)
    conn.commit()
    opt = input("Do you want to enter another entry? Y/N:")

conn.close()