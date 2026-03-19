import mysql.connector as sql

conn = sql.connect(user="root", host="localhost", password="b1s2a3h4", database="student")
if conn.is_connected():
    print("MySQL connected to Python successfully.")

cur = conn.cursor()
cur.execute("show tables")
data = cur.fetchall()
count = cur.rowcount
conn.close()

print(count, "entries found.")
print(type(data))
for i in data:
    print(i)