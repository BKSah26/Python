import mysql.connector as sql

conn = sql.connect(user="root", host="localhost", password="b1s2a3h4", database="student")
cur = conn.cursor()
cur.execute("select count(*) from students_1 where class = 12;")
data_1 = cur.fetchone()
cur.execute("select count(*) from students_1 where class = 12;")
data_2 = cur.fetchmany(1)
cur.execute("select count(*) from students_1 where class = 12;")
data_3 = cur.fetchall()
conn.close()

print("Fetchone:-", data_1)
print("Fetchmany:-", data_2)
print("Fetchall:-", data_3)