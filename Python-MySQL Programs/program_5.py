import mysql.connector as sql

conn = sql.connect(user="root", host="localhost", password="b1s2a3h4", database="student")
cur = conn.cursor()

opt = "Y"
while opt.upper() == "Y":
    Name = input("Enter name:")
    Adm_No = int(input("Enter admission no:"))
    Age = int(input("Enter age:"))
    Sports = input("Enter sports played by student:")
    query = "insert into students_3 values ('%s', %s, %s, '%s')"%(Name, Adm_No, Age, Sports)
    cur.execute(query)
    conn.commit()
    opt = input("Do you wish to enter another entry? Y/N:")
    
conn.close()