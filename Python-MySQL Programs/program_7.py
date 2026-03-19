import mysql.connector as sql

conn = sql.connect(user="root", host="localhost", password="b1s2a3h4", database="student")
cur = conn.cursor()
cur.execute("select * from student_4 where fee>5000")
data = cur.fetchall()
conn.close()

for i in data:
    print(i)