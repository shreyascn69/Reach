import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="your_database"
)

cursor = conn.cursor()

sql = "INSERT INTO students (name, age) VALUES (%s, %s)"
values = ("Alice", 21)

cursor.execute(sql, values)
conn.commit()

print(cursor.rowcount, "record inserted.")

cursor.close()
conn.close()